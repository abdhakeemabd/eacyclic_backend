import re
from datetime import timedelta
from unittest.mock import patch

from django.contrib.auth.models import User
from django.core import mail
from django.test import TestCase, override_settings
from django.utils import timezone
from rest_framework.test import APIClient

from .models import Delivery, OTPToken, Order, Product


@override_settings(
    EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend',
    EMAIL_SYNC_FOR_TESTS=True,
    ADMIN_NOTIFICATION_EMAIL='owner@eacyclic.com',
)
class StoreWorkflowTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.product = Product.objects.create(
            name='Aakeshya Dining Chair',
            description='Solid wood dining chair',
            price=1450,
            old_price=1700,
            category='Furniture',
            stock=10,
            isActive=True,
            freeShipping=True,
        )

    def test_health_endpoint(self):
        resp = self.client.get('/api/health')
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.data['status'], 'ok')

    def test_india_locations_endpoint(self):
        resp = self.client.get('/api/locations')
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.data['country'], 'India')
        self.assertIn('Kerala', resp.data['states'])
        self.assertIn('Kozhikode', resp.data['districts_by_state']['Kerala'])
        self.assertIn('Kochi', resp.data['cities_by_state']['Kerala'])

        state_resp = self.client.get('/api/locations?state=kerala')
        self.assertEqual(state_resp.status_code, 200)
        self.assertEqual(state_resp.data['country'], 'India')
        self.assertEqual(state_resp.data['state'], 'Kerala')
        self.assertIn('Kozhikode', state_resp.data['districts'])
        self.assertIn('Kochi', state_resp.data['cities'])

    def test_otp_login_sends_email_and_returns_token(self):
        resp = self.client.post('/api/auth/send-otp', {'email': 'buyer@example.com'}, format='json')
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.data['cooldown'], 30)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn('buyer@example.com', mail.outbox[0].to)
        match = re.search(r'(\d{6})', mail.outbox[0].subject)
        self.assertIsNotNone(match)
        otp1 = match.group(1)

        # Immediate resend enforces cooldown and returns retry_after
        resp_cooldown = self.client.post('/api/auth/send-otp', {'email': 'buyer@example.com'}, format='json')
        self.assertEqual(resp_cooldown.status_code, 429)
        self.assertIn('retry_after', resp_cooldown.data)

        # Simulate cooldown elapsed and resend OTP: must invalidate otp1 and issue a new code
        OTPToken.objects.filter(email='buyer@example.com').update(
            created_at=timezone.now() - timedelta(seconds=35)
        )
        resp_resend = self.client.post('/api/auth/send-otp', {'email': 'buyer@example.com'}, format='json')
        self.assertEqual(resp_resend.status_code, 200)
        self.assertEqual(len(mail.outbox), 2)
        otp2_match = re.search(r'(\d{6})', mail.outbox[1].subject)
        self.assertIsNotNone(otp2_match)
        otp2 = otp2_match.group(1)

        # Old OTP (if different) must be rejected; latest OTP must log user in
        if otp1 != otp2:
            bad_verify = self.client.post('/api/auth/verify-otp', {'email': 'buyer@example.com', 'otp': otp1}, format='json')
            self.assertEqual(bad_verify.status_code, 400)

        good_verify = self.client.post('/api/auth/verify-otp', {'email': 'buyer@example.com', 'otp': otp2}, format='json')
        self.assertEqual(good_verify.status_code, 200)
        self.assertIn('token', good_verify.data)

    def test_otp_delivery_failure_rolls_back_token_and_returns_503(self):
        with patch('api.views.send_otp_email_sync', return_value=(False, 'SMTP blocked')):
            resp = self.client.post('/api/auth/send-otp', {'email': 'fail@example.com'}, format='json')
        self.assertEqual(resp.status_code, 503)
        self.assertEqual(OTPToken.objects.filter(email='fail@example.com').count(), 0)

    def test_guest_order_creation_requires_authentication(self):
        payload = {
            'customer_name': 'Guest User',
            'customer_email': 'guest@example.com',
            'customer_phone': '9876543210',
            'shipping_address': 'Kozhikode, Kerala',
            'subtotal': 1450,
            'total': 1450,
            'items': [{'product_id': self.product.id, 'product_name': self.product.name, 'quantity': 1, 'price': 1450}],
        }
        resp = self.client.post('/api/orders', payload, format='json')
        self.assertEqual(resp.status_code, 401)

    def test_order_creation_sends_customer_and_admin_emails(self):
        customer = User.objects.create_user('customer1', 'customer@example.com', 'Pass12345!')
        self.client.force_authenticate(user=customer)
        payload = {
            'customer_name': 'Hakeem Customer',
            'customer_email': 'customer@example.com',
            'customer_phone': '9876543210',
            'shipping_address': 'Green Villa, Kozhikode, Kerala - 673001, India',
            'subtotal': 1450,
            'shipping_cost': 0,
            'tax': 0,
            'total': 1450,
            'payment_method': 'Cash on Delivery',
            'items': [
                {
                    'product_id': self.product.id,
                    'product_name': self.product.name,
                    'selected_size': 'Single Chair',
                    'selected_color': 'Solid Teak',
                    'quantity': 1,
                    'price': 1450,
                }
            ],
        }
        resp = self.client.post('/api/orders', payload, format='json')
        self.assertEqual(resp.status_code, 201)
        order_id = resp.data['id']
        self.assertTrue(Order.objects.filter(id=order_id).exists())
        self.assertTrue(Delivery.objects.filter(order_id=order_id).exists())

        # Both customer confirmation and admin alert should be sent
        self.assertEqual(len(mail.outbox), 2)
        recipients = [addr for msg in mail.outbox for addr in msg.to]
        self.assertIn('customer@example.com', recipients)
        self.assertIn('owner@eacyclic.com', recipients)
        self.assertIn(f'#{order_id}', mail.outbox[0].subject)

    def test_other_user_cannot_cancel_someone_elses_order(self):
        owner = User.objects.create_user('owner1', 'owner1@example.com', 'Pass12345!')
        stranger = User.objects.create_user('stranger', 'stranger@example.com', 'Pass12345!')
        order = Order.objects.create(
            id=5555555555,
            user=owner,
            customer_name='Owner One',
            customer_email='owner1@example.com',
            customer_phone='9876543210',
            shipping_address='Kozhikode, Kerala',
            subtotal=1450,
            total=1450,
        )
        self.client.force_authenticate(user=stranger)
        resp = self.client.post(f'/api/orders/{order.id}/cancel', {}, format='json')
        self.assertEqual(resp.status_code, 403)

    def test_status_update_sends_customer_email(self):
        admin = User.objects.create_superuser('adminuser', 'admin@eacyclic.com', 'StrongPass123!')
        order = Order.objects.create(
            id=1234567890,
            customer_name='Buyer',
            customer_email='buyer@example.com',
            customer_phone='9876543210',
            shipping_address='Kochi, Kerala',
            subtotal=1450,
            total=1450,
        )
        Delivery.objects.create(order=order, tracking_number='EAC1234567890AB')

        self.client.force_authenticate(user=admin)
        resp = self.client.patch(f'/api/orders/{order.id}/status', {'status': 'shipped'}, format='json')
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn('Shipped', mail.outbox[0].subject)
        self.assertIn('buyer@example.com', mail.outbox[0].to)

    def test_reorder_populates_user_cart(self):
        user = User.objects.create_user('repeatbuyer', 'repeat@example.com', 'Pass12345!')
        order = Order.objects.create(
            id=9876543210,
            user=user,
            customer_name='Repeat Buyer',
            customer_email='repeat@example.com',
            customer_phone='9876543210',
            shipping_address='Malappuram, Kerala',
            subtotal=2900,
            total=2900,
        )
        order.items.create(
            product_id=self.product.id,
            product_name=self.product.name,
            selected_size='Single Chair',
            selected_color='Solid Teak',
            quantity=2,
            price=1450,
        )

        self.client.force_authenticate(user=user)
        resp = self.client.post(f'/api/orders/{order.id}/reorder', {}, format='json')
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.data['added_count'], 1)
        self.assertEqual(len(resp.data['cart']['items']), 1)
        self.assertEqual(resp.data['cart']['items'][0]['quantity'], 2)


class ProductDataTests(TestCase):
    def make(self, **kwargs):
        return Product.objects.create(name='Item', description='x', price=100, category='x', **kwargs)

    def run_cleanup(self):
        from importlib import import_module
        from django.apps import apps
        import_module('api.migrations.0013_remove_placeholder_options').remove_placeholder_options(apps, None)

    def test_placeholder_options_are_removed(self):
        perfume = self.make(sizes=['50 ml', '100 ml', '200 ml'], colors=['Eau de Parfum', 'Intense Oud', 'Fresh Citrus'])
        dress = self.make(sizes=['S', 'M', 'L', 'XL', 'XXL'], colors=['Red', 'Green', 'Blue', 'Violet', 'Orange', 'Black', 'White'])
        self.run_cleanup()
        perfume.refresh_from_db()
        dress.refresh_from_db()
        self.assertEqual((perfume.sizes, perfume.colors), ([], []))
        self.assertEqual((dress.sizes, dress.colors), (['S', 'M', 'L', 'XL', 'XXL'], []))

    def test_real_options_are_kept(self):
        bed = self.make(
            sizes=['6.25 x 5 ft', '6.25 x 6 ft'], colors=['Akeshya Wood', 'Teak Wood', 'Walnut Finish'],
            variants=[{'size': '6.25 x 5 ft', 'price': 14000}, {'size': '6.25 x 6 ft', 'price': 19000}],
        )
        custom = self.make(sizes=['10 ml'], colors=['Amber'])
        self.run_cleanup()
        bed.refresh_from_db()
        custom.refresh_from_db()
        self.assertEqual(len(bed.colors), 3)
        self.assertEqual(len(bed.variants), 2)
        self.assertEqual((custom.sizes, custom.colors), (['10 ml'], ['Amber']))

    def test_reorder_uses_product_name_over_outdated_id(self):
        wrong = Product.objects.create(name='Chain', description='x', price=1, category='x')
        right = Product.objects.create(name='Flashlight', description='x', price=2, category='x')
        user = User.objects.create_user('buyer', 'buyer@example.com', 'pw')
        order = Order.objects.create(id=1, user=user, customer_name='B', customer_phone='1', shipping_address='x', total=2, subtotal=2)
        order.items.create(product_id=wrong.id, product_name='Flashlight', price=2)
        client = APIClient()
        client.force_authenticate(user)
        self.assertEqual(client.post(f'/api/orders/{order.id}/reorder').status_code, 200)
        self.assertEqual(user.cart.items.get().product_id, right.id)

    def test_new_products_never_reuse_redirected_ids(self):
        self.assertGreater(self.make().id, 100)
