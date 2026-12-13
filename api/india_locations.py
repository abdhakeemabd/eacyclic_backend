"""India-only states, districts, and cities dataset for delivery address selection."""

INDIA_COUNTRY = 'India'

INDIA_STATES = [
    'Andaman and Nicobar Islands',
    'Andhra Pradesh',
    'Arunachal Pradesh',
    'Assam',
    'Bihar',
    'Chandigarh',
    'Chhattisgarh',
    'Dadra and Nagar Haveli and Daman and Diu',
    'Delhi',
    'Goa',
    'Gujarat',
    'Haryana',
    'Himachal Pradesh',
    'Jammu and Kashmir',
    'Jharkhand',
    'Karnataka',
    'Kerala',
    'Ladakh',
    'Lakshadweep',
    'Madhya Pradesh',
    'Maharashtra',
    'Manipur',
    'Meghalaya',
    'Mizoram',
    'Nagaland',
    'Odisha',
    'Puducherry',
    'Punjab',
    'Rajasthan',
    'Sikkim',
    'Tamil Nadu',
    'Telangana',
    'Tripura',
    'Uttar Pradesh',
    'Uttarakhand',
    'West Bengal',
]

INDIA_DISTRICTS_BY_STATE = {
    'Andaman and Nicobar Islands': ['Nicobar', 'North and Middle Andaman', 'South Andaman'],
    'Andhra Pradesh': [
        'Alluri Sitharama Raju', 'Anakapalli', 'Ananthapuramu', 'Annamayya', 'Bapatla',
        'Chittoor', 'Dr. B.R. Ambedkar Konaseema', 'East Godavari', 'Eluru', 'Guntur',
        'Kakinada', 'Krishna', 'Kurnool', 'Nandyal', 'NTR', 'Palnadu',
        'Parvathipuram Manyam', 'Prakasam', 'Srikakulam', 'Sri Potti Sriramulu Nellore',
        'Sri Sathya Sai', 'Tirupati', 'Visakhapatnam', 'Vizianagaram', 'West Godavari', 'YSR Kadapa',
    ],
    'Arunachal Pradesh': [
        'Anjaw', 'Changlang', 'Dibang Valley', 'East Kameng', 'East Siang', 'Itanagar',
        'Kamle', 'Kra Daadi', 'Kurung Kumey', 'Lepa Rada', 'Lohit', 'Longding',
        'Lower Dibang Valley', 'Lower Siang', 'Lower Subansiri', 'Namsai', 'Pakke Kessang',
        'Papum Pare', 'Shi Yomi', 'Siang', 'Tawang', 'Tirap', 'Upper Siang',
        'Upper Subansiri', 'West Kameng', 'West Siang',
    ],
    'Assam': [
        'Baksa', 'Barpeta', 'Biswanath', 'Bongaigaon', 'Cachar', 'Charaideo', 'Chirang',
        'Darrang', 'Dhemaji', 'Dhubri', 'Dibrugarh', 'Dima Hasao', 'Goalpara', 'Golaghat',
        'Hailakandi', 'Hojai', 'Jorhat', 'Kamrup', 'Kamrup Metropolitan', 'Karbi Anglong',
        'Karimganj', 'Kokrajhar', 'Lakhimpur', 'Majuli', 'Morigaon', 'Nagaon', 'Nalbari',
        'Sivasagar', 'Sonitpur', 'South Salmara-Mankachar', 'Tamulpur', 'Tinsukia',
        'Udalguri', 'West Karbi Anglong',
    ],
    'Bihar': [
        'Araria', 'Arwal', 'Aurangabad', 'Banka', 'Begusarai', 'Bhagalpur', 'Bhojpur',
        'Buxar', 'Darbhanga', 'East Champaran', 'Gaya', 'Gopalganj', 'Jamui', 'Jehanabad',
        'Kaimur', 'Katihar', 'Khagaria', 'Kishanganj', 'Lakhisarai', 'Madhepura',
        'Madhubani', 'Munger', 'Muzaffarpur', 'Nalanda', 'Nawada', 'Patna', 'Purnia',
        'Rohtas', 'Saharsa', 'Samastipur', 'Saran', 'Sheikhpura', 'Sheohar', 'Sitamarhi',
        'Siwan', 'Supaul', 'Vaishali', 'West Champaran',
    ],
    'Chandigarh': ['Chandigarh'],
    'Chhattisgarh': [
        'Balod', 'Baloda Bazar', 'Balrampur', 'Bastar', 'Bemetara', 'Bijapur', 'Bilaspur',
        'Dantewada', 'Dhamtari', 'Durg', 'Gariaband', 'Gaurela-Pendra-Marwahi',
        'Janjgir-Champa', 'Jashpur', 'Kabirdham', 'Kanker', 'Khairagarh-Chhuikhadan-Gandai',
        'Kondagaon', 'Korba', 'Koriya', 'Mahasamund', 'Manendragarh-Chirmiri-Bharatpur',
        'Mohla-Manpur-Ambagarh Chowki', 'Mungeli', 'Narayanpur', 'Raigarh', 'Raipur',
        'Rajnandgaon', 'Sakti', 'Sarangarh-Bilaigarh', 'Sukma', 'Surajpur', 'Surguja',
    ],
    'Dadra and Nagar Haveli and Daman and Diu': ['Dadra and Nagar Haveli', 'Daman', 'Diu'],
    'Delhi': [
        'Central Delhi', 'East Delhi', 'New Delhi', 'North Delhi', 'North East Delhi',
        'North West Delhi', 'Shahdara', 'South Delhi', 'South East Delhi',
        'South West Delhi', 'West Delhi',
    ],
    'Goa': ['North Goa', 'South Goa'],
    'Gujarat': [
        'Ahmedabad', 'Amreli', 'Anand', 'Aravalli', 'Banaskantha', 'Bharuch', 'Bhavnagar',
        'Botad', 'Chhota Udaipur', 'Dahod', 'Dang', 'Devbhoomi Dwarka', 'Gandhinagar',
        'Gir Somnath', 'Jamnagar', 'Junagadh', 'Kheda', 'Kutch', 'Mahisagar', 'Mehsana',
        'Morbi', 'Narmada', 'Navsari', 'Panchmahal', 'Patan', 'Porbandar', 'Rajkot',
        'Sabarkantha', 'Surat', 'Surendranagar', 'Tapi', 'Vadodara', 'Valsad',
    ],
    'Haryana': [
        'Ambala', 'Bhiwani', 'Charkhi Dadri', 'Faridabad', 'Fatehabad', 'Gurugram',
        'Hisar', 'Jhajjar', 'Jind', 'Kaithal', 'Karnal', 'Kurukshetra', 'Mahendragarh',
        'Nuh', 'Palwal', 'Panchkula', 'Panipat', 'Rewari', 'Rohtak', 'Sirsa',
        'Sonipat', 'Yamunanagar',
    ],
    'Himachal Pradesh': [
        'Bilaspur', 'Chamba', 'Hamirpur', 'Kangra', 'Kinnaur', 'Kullu',
        'Lahaul and Spiti', 'Mandi', 'Shimla', 'Sirmaur', 'Solan', 'Una',
    ],
    'Jammu and Kashmir': [
        'Anantnag', 'Bandipora', 'Baramulla', 'Budgam', 'Doda', 'Ganderbal', 'Jammu',
        'Kathua', 'Kishtwar', 'Kulgam', 'Kupwara', 'Poonch', 'Pulwama', 'Rajouri',
        'Ramban', 'Reasi', 'Samba', 'Shopian', 'Srinagar', 'Udhampur',
    ],
    'Jharkhand': [
        'Bokaro', 'Chatra', 'Deoghar', 'Dhanbad', 'Dumka', 'East Singhbhum', 'Garhwa',
        'Giridih', 'Godda', 'Gumla', 'Hazaribagh', 'Jamtara', 'Khunti', 'Koderma',
        'Latehar', 'Lohardaga', 'Pakur', 'Palamu', 'Ramgarh', 'Ranchi', 'Sahibganj',
        'Seraikela Kharsawan', 'Simdega', 'West Singhbhum',
    ],
    'Karnataka': [
        'Bagalkot', 'Ballari', 'Belagavi', 'Bengaluru Rural', 'Bengaluru Urban', 'Bidar',
        'Chamarajanagar', 'Chikkaballapur', 'Chikkamagaluru', 'Chitradurga', 'Dakshina Kannada',
        'Davanagere', 'Dharwad', 'Gadag', 'Hassan', 'Haveri', 'Kalaburagi', 'Kodagu',
        'Kolar', 'Koppal', 'Mandya', 'Mysuru', 'Raichur', 'Ramanagara', 'Shivamogga',
        'Tumakuru', 'Udupi', 'Uttara Kannada', 'Vijayanagara', 'Vijayapura', 'Yadgir',
    ],
    'Kerala': [
        'Alappuzha', 'Ernakulam', 'Idukki', 'Kannur', 'Kasaragod', 'Kollam',
        'Kottayam', 'Kozhikode', 'Malappuram', 'Palakkad', 'Pathanamthitta',
        'Thiruvananthapuram', 'Thrissur', 'Wayanad',
    ],
    'Ladakh': ['Kargil', 'Leh'],
    'Lakshadweep': ['Lakshadweep'],
    'Madhya Pradesh': [
        'Agar Malwa', 'Alirajpur', 'Anuppur', 'Ashoknagar', 'Balaghat', 'Barwani', 'Betul',
        'Bhind', 'Bhopal', 'Burhanpur', 'Chhatarpur', 'Chhindwara', 'Damoh', 'Datia',
        'Dewas', 'Dhar', 'Dindori', 'Guna', 'Gwalior', 'Harda', 'Indore', 'Jabalpur',
        'Jhabua', 'Katni', 'Khandwa', 'Khargone', 'Maihar', 'Mandla', 'Mandsaur',
        'Mauganj', 'Morena', 'Narmadapuram', 'Narsinghpur', 'Neemuch', 'Niwari', 'Panna',
        'Pandhurna', 'Raisen', 'Rajgarh', 'Ratlam', 'Rewa', 'Sagar', 'Satna', 'Sehore',
        'Seoni', 'Shahdol', 'Shajapur', 'Sheopur', 'Shivpuri', 'Sidhi', 'Singrauli',
        'Tikamgarh', 'Ujjain', 'Umaria', 'Vidisha',
    ],
    'Maharashtra': [
        'Ahilyanagar', 'Akola', 'Amravati', 'Beed', 'Bhandara', 'Buldhana', 'Chandrapur',
        'Chhatrapati Sambhajinagar', 'Dharashiv', 'Dhule', 'Gadchiroli', 'Gondia',
        'Hingoli', 'Jalgaon', 'Jalna', 'Kolhapur', 'Latur', 'Mumbai City', 'Mumbai Suburban',
        'Nagpur', 'Nanded', 'Nandurbar', 'Nashik', 'Palghar', 'Parbhani', 'Pune',
        'Raigad', 'Ratnagiri', 'Sangli', 'Satara', 'Sindhudurg', 'Solapur', 'Thane',
        'Wardha', 'Washim', 'Yavatmal',
    ],
    'Manipur': [
        'Bishnupur', 'Chandel', 'Churachandpur', 'Imphal East', 'Imphal West', 'Jiribam',
        'Kakching', 'Kamjong', 'Kangpokpi', 'Noney', 'Pherzawl', 'Senapati',
        'Tamenglong', 'Tengnoupal', 'Thoubal', 'Ukhrul',
    ],
    'Meghalaya': [
        'East Garo Hills', 'East Jaintia Hills', 'East Khasi Hills', 'Eastern West Khasi Hills',
        'North Garo Hills', 'Ri Bhoi', 'South Garo Hills', 'South West Garo Hills',
        'South West Khasi Hills', 'West Garo Hills', 'West Jaintia Hills', 'West Khasi Hills',
    ],
    'Mizoram': [
        'Aizawl', 'Champhai', 'Hnahthial', 'Khawzawl', 'Kolasib', 'Lawngtlai',
        'Lunglei', 'Mamit', 'Saiha', 'Saitual', 'Serchhip',
    ],
    'Nagaland': [
        'Chümoukedima', 'Dimapur', 'Kiphire', 'Kohima', 'Longleng', 'Mokokchung',
        'Mon', 'Niuland', 'Noklak', 'Peren', 'Phek', 'Shamator', 'Tseminyü',
        'Tuensang', 'Wokha', 'Zünheboto',
    ],
    'Odisha': [
        'Angul', 'Balangir', 'Balasore', 'Bargarh', 'Bhadrak', 'Boudh', 'Cuttack',
        'Deogarh', 'Dhenkanal', 'Gajapati', 'Ganjam', 'Jagatsinghpur', 'Jajpur',
        'Jharsuguda', 'Kalahandi', 'Kandhamal', 'Kendrapara', 'Kendujhar', 'Khordha',
        'Koraput', 'Malkangiri', 'Mayurbhanj', 'Nabarangpur', 'Nayagarh', 'Nuapada',
        'Puri', 'Rayagada', 'Sambalpur', 'Subarnapur', 'Sundargarh',
    ],
    'Puducherry': ['Karaikal', 'Mahe', 'Puducherry', 'Yanam'],
    'Punjab': [
        'Amritsar', 'Barnala', 'Bathinda', 'Faridkot', 'Fatehgarh Sahib', 'Fazilka',
        'Ferozepur', 'Gurdaspur', 'Hoshiarpur', 'Jalandhar', 'Kapurthala', 'Ludhiana',
        'Malerkotla', 'Mansa', 'Moga', 'Pathankot', 'Patiala', 'Rupnagar',
        'Sahibzada Ajit Singh Nagar', 'Sangrur', 'Shahid Bhagat Singh Nagar',
        'Sri Muktsar Sahib', 'Tarn Taran',
    ],
    'Rajasthan': [
        'Ajmer', 'Alwar', 'Anupgarh', 'Balotra', 'Banswara', 'Baran', 'Barmer',
        'Beawar', 'Bharatpur', 'Bhilwara', 'Bikaner', 'Bundi', 'Chittorgarh', 'Churu',
        'Dausa', 'Deeg', 'Dholpur', 'Didwana-Kuchaman', 'Dudu', 'Dungarpur',
        'Gangapur City', 'Hanumangarh', 'Jaipur', 'Jaisalmer', 'Jalore', 'Jhalawar',
        'Jhunjhunu', 'Jodhpur', 'Karauli', 'Kekri', 'Khairthal-Tijara', 'Kota',
        'Kotputli-Behror', 'Nagaur', 'Neem Ka Thana', 'Pali', 'Phalodi', 'Pratapgarh',
        'Rajsamand', 'Salumbar', 'Sanchore', 'Sawai Madhopur', 'Shahpura', 'Sikar',
        'Sirohi', 'Sri Ganganagar', 'Tonk', 'Udaipur',
    ],
    'Sikkim': ['Gangtok', 'Gyalshing', 'Mangan', 'Namchi', 'Pakyong', 'Soreng'],
    'Tamil Nadu': [
        'Ariyalur', 'Chengalpattu', 'Chennai', 'Coimbatore', 'Cuddalore', 'Dharmapuri',
        'Dindigul', 'Erode', 'Kallakurichi', 'Kanchipuram', 'Kanyakumari', 'Karur',
        'Krishnagiri', 'Madurai', 'Mayiladuthurai', 'Nagapattinam', 'Namakkal',
        'Nilgiris', 'Perambalur', 'Pudukkottai', 'Ramanathapuram', 'Ranipet', 'Salem',
        'Sivaganga', 'Tenkasi', 'Thanjavur', 'Theni', 'Thoothukudi', 'Tiruchirappalli',
        'Tirunelveli', 'Tirupathur', 'Tiruppur', 'Tiruvallur', 'Tiruvannamalai',
        'Tiruvarur', 'Vellore', 'Viluppuram', 'Virudhunagar',
    ],
    'Telangana': [
        'Adilabad', 'Bhadradri Kothagudem', 'Hanumakonda', 'Hyderabad', 'Jagtial', 'Jangaon',
        'Jayashankar Bhupalpally', 'Jogulamba Gadwal', 'Kamareddy', 'Karimnagar', 'Khammam',
        'Kumuram Bheem Asifabad', 'Mahabubabad', 'Mahabubnagar', 'Mancherial', 'Medak',
        'Medchal-Malkajgiri', 'Mulugu', 'Nagarkurnool', 'Nalgonda', 'Narayanpet',
        'Nirmal', 'Nizamabad', 'Peddapalli', 'Rajanna Sircilla', 'Ranga Reddy',
        'Sangareddy', 'Siddipet', 'Suryapet', 'Vikarabad', 'Wanaparthy', 'Warangal',
        'Yadadri Bhuvanagiri',
    ],
    'Tripura': [
        'Dhalai', 'Gomati', 'Khowai', 'North Tripura', 'Sepahijala', 'South Tripura',
        'Unakoti', 'West Tripura',
    ],
    'Uttar Pradesh': [
        'Agra', 'Aligarh', 'Ambedkar Nagar', 'Amethi', 'Amroha', 'Auraiya', 'Ayodhya',
        'Azamgarh', 'Badaun', 'Baghpat', 'Bahraich', 'Ballia', 'Balrampur', 'Banda',
        'Barabanki', 'Bareilly', 'Basti', 'Bhadohi', 'Bijnor', 'Bulandshahr', 'Chandauli',
        'Chitrakoot', 'Deoria', 'Etah', 'Etawah', 'Farrukhabad', 'Fatehpur', 'Firozabad',
        'Gautam Buddha Nagar', 'Ghaziabad', 'Ghazipur', 'Gonda', 'Gorakhpur', 'Hamirpur',
        'Hapur', 'Hardoi', 'Hathras', 'Jalaun', 'Jaunpur', 'Jhansi', 'Kannauj',
        'Kanpur Dehat', 'Kanpur Nagar', 'Kasganj', 'Kaushambi', 'Kheri', 'Kushinagar',
        'Lalitpur', 'Lucknow', 'Maharajganj', 'Mahoba', 'Mainpuri', 'Mathura', 'Mau',
        'Meerut', 'Mirzapur', 'Moradabad', 'Muzaffarnagar', 'Pilibhit', 'Pratapgarh',
        'Prayagraj', 'Raebareli', 'Rampur', 'Saharanpur', 'Sambhal', 'Sant Kabir Nagar',
        'Shahjahanpur', 'Shamli', 'Shravasti', 'Siddharthnagar', 'Sitapur', 'Sonbhadra',
        'Sultanpur', 'Unnao', 'Varanasi',
    ],
    'Uttarakhand': [
        'Almora', 'Bageshwar', 'Chamoli', 'Champawat', 'Dehradun', 'Haridwar',
        'Nainital', 'Pauri Garhwal', 'Pithoragarh', 'Rudraprayag', 'Tehri Garhwal',
        'Udham Singh Nagar', 'Uttarkashi',
    ],
    'West Bengal': [
        'Alipurduar', 'Bankura', 'Birbhum', 'Cooch Behar', 'Dakshin Dinajpur', 'Darjeeling',
        'Hooghly', 'Howrah', 'Jalpaiguri', 'Jhargram', 'Kalimpong', 'Kolkata', 'Malda',
        'Murshidabad', 'Nadia', 'North 24 Parganas', 'Paschim Bardhaman', 'Paschim Medinipur',
        'Purba Bardhaman', 'Purba Medinipur', 'Purulia', 'South 24 Parganas', 'Uttar Dinajpur',
    ],
}

INDIA_CITIES_BY_STATE = {
    'Andaman and Nicobar Islands': ['Bamboo Flat', 'Car Nicobar', 'Diglipur', 'Garacharma', 'Mayabunder', 'Port Blair', 'Rangat'],
    'Andhra Pradesh': [
        'Adoni', 'Amalapuram', 'Anakapalle', 'Anantapur', 'Bapatla', 'Bhimavaram', 'Chilakaluripet',
        'Chittoor', 'Dharmavaram', 'Eluru', 'Gudur', 'Guntakal', 'Guntur', 'Hindupur', 'Kadapa',
        'Kakinada', 'Kavali', 'Kurnool', 'Machilipatnam', 'Madanapalle', 'Mangalagiri', 'Nandyal',
        'Narasaraopet', 'Nellore', 'Nidadavole', 'Ongole', 'Palakollu', 'Parvathipuram', 'Piduguralla',
        'Proddatur', 'Rajahmundry', 'Rayachoti', 'Srikakulam', 'Srikalahasti', 'Tadepalligudem',
        'Tadipatri', 'Tenali', 'Tirupati', 'Tuni', 'Vijayawada', 'Visakhapatnam', 'Vizianagaram',
    ],
    'Arunachal Pradesh': [
        'Aalo', 'Bomdila', 'Changlang', 'Daporijo', 'Itanagar', 'Khonsa', 'Naharlagun',
        'Namsai', 'Pasighat', 'Roing', 'Seppa', 'Tawang', 'Tezu', 'Yingkiong', 'Ziro',
    ],
    'Assam': [
        'Barpeta', 'Bongaigaon', 'Dhemaji', 'Dhubri', 'Dibrugarh', 'Diphu', 'Goalpara',
        'Golaghat', 'Guwahati', 'Haflong', 'Hailakandi', 'Hojai', 'Jorhat', 'Karimganj',
        'Kokrajhar', 'Lakhimpur', 'Mangaldoi', 'Morigaon', 'Nagaon', 'Nalbari',
        'North Lakhimpur', 'Rangia', 'Sibsagar', 'Silchar', 'Sivasagar', 'Tezpur', 'Tinsukia',
    ],
    'Bihar': [
        'Araria', 'Arrah', 'Aurangabad', 'Bagaha', 'Begusarai', 'Bettiah', 'Bhabua',
        'Bhagalpur', 'Bihar Sharif', 'Buxar', 'Chhapra', 'Danapur', 'Darbhanga', 'Dehri',
        'Forbesganj', 'Gaya', 'Gopalganj', 'Hajipur', 'Jamalpur', 'Jamui', 'Jehanabad',
        'Katihar', 'Khagaria', 'Kishanganj', 'Lakhisarai', 'Madhepura', 'Madhubani',
        'Motihari', 'Munger', 'Muzaffarpur', 'Nawada', 'Patna', 'Purnia', 'Saharsa',
        'Samastipur', 'Sasaram', 'Sitamarhi', 'Siwan', 'Supaul',
    ],
    'Chandigarh': ['Chandigarh', 'Manimajra'],
    'Chhattisgarh': [
        'Ambikapur', 'Balod', 'Baloda Bazar', 'Bhatapara', 'Bhilai', 'Bilaspur', 'Chirmiri',
        'Dalli-Rajhara', 'Dhamtari', 'Dongargarh', 'Durg', 'Jagdalpur', 'Janjgir', 'Jashpur',
        'Kanker', 'Kawardha', 'Kondagaon', 'Korba', 'Mahasamund', 'Mungeli', 'Naya Raipur',
        'Raigarh', 'Raipur', 'Rajnandgaon', 'Sakti', 'Tilda Newra',
    ],
    'Dadra and Nagar Haveli and Daman and Diu': ['Amli', 'Daman', 'Diu', 'Naroli', 'Silvassa'],
    'Delhi': [
        'Connaught Place', 'Delhi', 'Dwarka', 'Janakpuri', 'Karol Bagh', 'Lajpat Nagar',
        'Mayur Vihar', 'Najafgarh', 'Narela', 'New Delhi', 'Okhla', 'Pitampura',
        'Rohini', 'Saket', 'Shahdara', 'Vasant Kunj',
    ],
    'Goa': ['Bicholim', 'Canacona', 'Curchorem', 'Mapusa', 'Margao', 'Mormugao', 'Panaji', 'Ponda', 'Sanquelim', 'Vasco da Gama'],
    'Gujarat': [
        'Ahmedabad', 'Amreli', 'Anand', 'Ankleshwar', 'Bardoli', 'Bharuch', 'Bhavnagar',
        'Bhuj', 'Botad', 'Dahod', 'Deesa', 'Dholka', 'Dwarka', 'Gandhidham', 'Gandhinagar',
        'Godhra', 'Gondal', 'Himatnagar', 'Jamnagar', 'Jetpur', 'Junagadh', 'Kalol',
        'Keshod', 'Khambhat', 'Mahuva', 'Mehsana', 'Modasa', 'Morbi', 'Nadiad', 'Navsari',
        'Palanpur', 'Patan', 'Porbandar', 'Rajkot', 'Sanand', 'Savarkundla', 'Surat',
        'Surendranagar', 'Vadodara', 'Valsad', 'Vapi', 'Veraval', 'Visnagar',
    ],
    'Haryana': [
        'Ambala', 'Bahadurgarh', 'Ballabhgarh', 'Bhiwani', 'Charkhi Dadri', 'Dabwali',
        'Faridabad', 'Fatehabad', 'Gohana', 'Gurugram', 'Hansi', 'Hisar', 'Jind',
        'Kaithal', 'Karnal', 'Kurukshetra', 'Mahendragarh', 'Manesar', 'Narnaul', 'Narwana',
        'Palwal', 'Panchkula', 'Panipat', 'Pinjore', 'Rewari', 'Rohtak', 'Sirsa',
        'Sohna', 'Sonipat', 'Thanesar', 'Tohana', 'Yamunanagar',
    ],
    'Himachal Pradesh': [
        'Baddi', 'Bilaspur', 'Chamba', 'Dalhousie', 'Dharamshala', 'Hamirpur', 'Kangra',
        'Keylong', 'Kullu', 'Manali', 'Mandi', 'Nahan', 'Nalagarh', 'Palampur',
        'Paonta Sahib', 'Parwanoo', 'Rampur', 'Shimla', 'Solan', 'Sundarnagar', 'Una',
    ],
    'Jammu and Kashmir': [
        'Akhnoor', 'Anantnag', 'Awantipora', 'Bandipora', 'Baramulla', 'Budgam', 'Doda',
        'Ganderbal', 'Handwara', 'Jammu', 'Kathua', 'Kishtwar', 'Kulgam', 'Kupwara',
        'Pampore', 'Poonch', 'Pulwama', 'Rajouri', 'Ramban', 'Reasi', 'Samba',
        'Shopian', 'Sopore', 'Srinagar', 'Udhampur',
    ],
    'Jharkhand': [
        'Adityapur', 'Bokaro Steel City', 'Chaibasa', 'Chakradharpur', 'Chatra', 'Chirkunda',
        'Daltonganj', 'Deoghar', 'Dhanbad', 'Dumka', 'Garhwa', 'Ghatshila', 'Giridih',
        'Godda', 'Gumla', 'Hazaribagh', 'Jamshedpur', 'Jamtara', 'Jharia', 'Jhumri Telaiya',
        'Khunti', 'Lohardaga', 'Madhupur', 'Medininagar', 'Pakur', 'Phusro', 'Ramgarh',
        'Ranchi', 'Sahibganj', 'Simdega',
    ],
    'Karnataka': [
        'Bagalkot', 'Ballari', 'Belagavi', 'Bengaluru', 'Bhadravati', 'Bidar', 'Chamarajanagar',
        'Chikkaballapur', 'Chikkamagaluru', 'Chintamani', 'Chitradurga', 'Dandeli', 'Davanagere',
        'Dharwad', 'Gadag', 'Gangavathi', 'Gokak', 'Hassan', 'Haveri', 'Hosapete', 'Hubballi',
        'Kalaburagi', 'Karwar', 'Kolar', 'Koppal', 'Madikeri', 'Mandya', 'Mangaluru',
        'Manipal', 'Mysuru', 'Puttur', 'Raichur', 'Ramanagara', 'Ranebennuru', 'Robertsonpet',
        'Shivamogga', 'Sindhanur', 'Sirsi', 'Tumakuru', 'Udupi', 'Vijayapura', 'Yadgir',
    ],
    'Kerala': [
        'Adoor', 'Alappuzha', 'Aluva', 'Angamaly', 'Attingal', 'Chalakudy', 'Changanassery',
        'Chavakkad', 'Chengannur', 'Cherpulassery', 'Cherthala', 'Chittur', 'Edavannappara',
        'Ernakulam', 'Feroke', 'Guruvayur', 'Haripad', 'Idukki', 'Irinjalakuda', 'Kalamassery',
        'Kalpetta', 'Kanhangad', 'Kannur', 'Karunagappally', 'Kasaragod', 'Kattappana',
        'Kayamkulam', 'Kochi', 'Kodungallur', 'Kollam', 'Kondotty', 'Kothamangalam',
        'Kottakkal', 'Kottayam', 'Koyilandy', 'Kozhikode', 'Kunnamkulam', 'Malappuram',
        'Mananthavady', 'Manjeri', 'Mannarkkad', 'Maradu', 'Mattannur', 'Mavelikkara',
        'Mukkam', 'Munnar', 'Muvattupuzha', 'Nedumangad', 'Neyyattinkara', 'Nilambur',
        'North Paravur', 'Ottapalam', 'Pala', 'Palakkad', 'Pandalam', 'Parappanangadi',
        'Pathanamthitta', 'Pattambi', 'Payyannur', 'Perinthalmanna', 'Perumbavoor', 'Ponnani',
        'Punalur', 'Ramanattukara', 'Shoranur', 'Sulthan Bathery', 'Taliparamba',
        'Thalassery', 'Thiruvalla', 'Thiruvananthapuram', 'Thodupuzha', 'Thripunithura',
        'Thrissur', 'Tirur', 'Tirurangadi', 'Vadakara', 'Vaikom', 'Valanchery', 'Varkala',
        'Wadakkanchery', 'Wayanad',
    ],
    'Ladakh': ['Diskit', 'Dras', 'Kargil', 'Leh', 'Nubra', 'Padum'],
    'Lakshadweep': ['Agatti', 'Amini', 'Andrott', 'Bitra', 'Chetlat', 'Kadmat', 'Kalpeni', 'Kavaratti', 'Kiltan', 'Minicoy'],
    'Madhya Pradesh': [
        'Balaghat', 'Betul', 'Bhind', 'Bhopal', 'Bina', 'Burhanpur', 'Chhatarpur', 'Chhindwara',
        'Damoh', 'Datia', 'Dewas', 'Dhar', 'Guna', 'Gwalior', 'Harda', 'Hoshangabad', 'Indore',
        'Itarsi', 'Jabalpur', 'Katni', 'Khandwa', 'Khargone', 'Mandla', 'Mandsaur', 'Mhow',
        'Morena', 'Nagda', 'Narmadapuram', 'Narsinghpur', 'Neemuch', 'Panna', 'Pithampur',
        'Raisen', 'Ratlam', 'Rewa', 'Sagar', 'Satna', 'Sehore', 'Seoni', 'Shahdol',
        'Shajapur', 'Shivpuri', 'Singrauli', 'Tikamgarh', 'Ujjain', 'Vidisha',
    ],
    'Maharashtra': [
        'Ahilyanagar', 'Akola', 'Alibag', 'Ambarnath', 'Amravati', 'Badlapur', 'Baramati',
        'Beed', 'Bhandara', 'Bhiwandi', 'Bhusawal', 'Buldhana', 'Chandrapur',
        'Chhatrapati Sambhajinagar', 'Chiplun', 'Dharashiv', 'Dhule', 'Dombivli', 'Gondia',
        'Hingoli', 'Ichalkaranji', 'Jalgaon', 'Jalna', 'Kalyan', 'Karad', 'Khopoli',
        'Kolhapur', 'Latur', 'Lonavala', 'Malegaon', 'Mira-Bhayandar', 'Mumbai', 'Nagpur',
        'Nanded', 'Nandurbar', 'Nashik', 'Navi Mumbai', 'Panvel', 'Parbhani', 'Pimpri-Chinchwad',
        'Pune', 'Ratnagiri', 'Sangli', 'Satara', 'Solapur', 'Thane', 'Ulhasnagar',
        'Vasai-Virar', 'Wardha', 'Washim', 'Yavatmal',
    ],
    'Manipur': ['Bishnupur', 'Chandel', 'Churachandpur', 'Imphal', 'Jiribam', 'Kakching', 'Kangpokpi', 'Moreh', 'Senapati', 'Tamenglong', 'Thoubal', 'Ukhrul'],
    'Meghalaya': ['Baghmara', 'Cherrapunji', 'Jowai', 'Mairang', 'Nongpoh', 'Nongstoin', 'Resubelpara', 'Shillong', 'Tura', 'Williamnagar'],
    'Mizoram': ['Aizawl', 'Champhai', 'Hnahthial', 'Khawzawl', 'Kolasib', 'Lawngtlai', 'Lunglei', 'Mamit', 'Saiha', 'Saitual', 'Serchhip'],
    'Nagaland': ['Chümoukedima', 'Dimapur', 'Kiphire', 'Kohima', 'Longleng', 'Mokokchung', 'Mon', 'Peren', 'Phek', 'Tuensang', 'Wokha', 'Zünheboto'],
    'Odisha': [
        'Angul', 'Balangir', 'Balasore', 'Barbil', 'Bargarh', 'Baripada', 'Berhampur',
        'Bhadrak', 'Bhawanipatna', 'Bhubaneswar', 'Boudh', 'Cuttack', 'Deogarh', 'Dhenkanal',
        'Jagatsinghpur', 'Jajpur', 'Jeypore', 'Jharsuguda', 'Kendrapara', 'Kendujhar',
        'Khordha', 'Koraput', 'Malkangiri', 'Nabarangpur', 'Nayagarh', 'Nuapada',
        'Paradeep', 'Paralakhemundi', 'Phulbani', 'Puri', 'Rayagada', 'Rourkela',
        'Sambalpur', 'Sonepur', 'Sundargarh', 'Talcher',
    ],
    'Puducherry': ['Karaikal', 'Mahe', 'Oulgaret', 'Puducherry', 'Yanam'],
    'Punjab': [
        'Abohar', 'Amritsar', 'Barnala', 'Batala', 'Bathinda', 'Dhuri', 'Faridkot',
        'Fatehgarh Sahib', 'Fazilka', 'Ferozepur', 'Gobindgarh', 'Gurdaspur', 'Hoshiarpur',
        'Jagraon', 'Jalandhar', 'Kapurthala', 'Khanna', 'Kharar', 'Kotkapura', 'Ludhiana',
        'Malerkotla', 'Malout', 'Mansa', 'Moga', 'Mohali', 'Muktsar', 'Nabha', 'Nangal',
        'Pathankot', 'Patiala', 'Phagwara', 'Rajpura', 'Rupnagar', 'Sangrur', 'Sunam',
        'Tarn Taran', 'Zirakpur',
    ],
    'Rajasthan': [
        'Abu Road', 'Ajmer', 'Alwar', 'Banswara', 'Baran', 'Barmer', 'Beawar', 'Bharatpur',
        'Bhilwara', 'Bhiwadi', 'Bikaner', 'Bundi', 'Chittorgarh', 'Churu', 'Dausa',
        'Dholpur', 'Dungarpur', 'Hanumangarh', 'Jaipur', 'Jaisalmer', 'Jalore', 'Jhalawar',
        'Jhunjhunu', 'Jodhpur', 'Karauli', 'Kishangarh', 'Kota', 'Makrana', 'Nagaur',
        'Neemrana', 'Pali', 'Phalodi', 'Pratapgarh', 'Rajsamand', 'Sawai Madhopur',
        'Sikar', 'Sirohi', 'Sri Ganganagar', 'Sujangarh', 'Tonk', 'Udaipur',
    ],
    'Sikkim': ['Gangtok', 'Gyalshing', 'Jorethang', 'Mangan', 'Namchi', 'Nayabazar', 'Pakyong', 'Rangpo', 'Singtam', 'Soreng'],
    'Tamil Nadu': [
        'Ambur', 'Arakkonam', 'Ariyalur', 'Avadi', 'Chengalpattu', 'Chennai', 'Chidambaram',
        'Coimbatore', 'Cuddalore', 'Dharmapuri', 'Dindigul', 'Erode', 'Gobichettipalayam',
        'Gudiyatham', 'Hosur', 'Kanchipuram', 'Karaikudi', 'Karur', 'Kovilpatti', 'Krishnagiri',
        'Kumbakonam', 'Madurai', 'Mayiladuthurai', 'Mettupalayam', 'Nagapattinam', 'Nagercoil',
        'Namakkal', 'Neyveli', 'Ooty', 'Palani', 'Paramakudi', 'Perambalur', 'Pollachi',
        'Pudukkottai', 'Rajapalayam', 'Ramanathapuram', 'Ranipet', 'Salem', 'Sivaganga',
        'Sivakasi', 'Tambaram', 'Tenkasi', 'Thanjavur', 'Theni', 'Thoothukudi',
        'Tiruchirappalli', 'Tirunelveli', 'Tiruppur', 'Tiruvallur', 'Tiruvannamalai',
        'Tiruvarur', 'Udumalaipettai', 'Vaniyambadi', 'Vellore', 'Viluppuram', 'Virudhunagar',
    ],
    'Telangana': [
        'Adilabad', 'Armoor', 'Bhadrachalam', 'Bhongir', 'Bodhan', 'Gadwal', 'Hyderabad',
        'Jagtial', 'Jangaon', 'Kamareddy', 'Karimnagar', 'Khammam', 'Kothagudem',
        'Mahabubabad', 'Mahabubnagar', 'Mancherial', 'Medak', 'Miryalaguda', 'Nagarkurnool',
        'Nalgonda', 'Nirmal', 'Nizamabad', 'Palwancha', 'Peddapalli', 'Ramagundam',
        'Sangareddy', 'Secunderabad', 'Siddipet', 'Sircilla', 'Suryapet', 'Tandur',
        'Vikarabad', 'Wanaparthy', 'Warangal', 'Zahirabad',
    ],
    'Tripura': ['Agartala', 'Ambassa', 'Belonia', 'Dharmanagar', 'Kailashahar', 'Khowai', 'Sabroom', 'Santirbazar', 'Sonamura', 'Udaipur'],
    'Uttar Pradesh': [
        'Agra', 'Aligarh', 'Amroha', 'Ayodhya', 'Azamgarh', 'Badaun', 'Bahraich', 'Ballia',
        'Banda', 'Barabanki', 'Bareilly', 'Basti', 'Bijnor', 'Bulandshahr', 'Deoria',
        'Etah', 'Etawah', 'Farrukhabad', 'Fatehpur', 'Firozabad', 'Ghaziabad', 'Ghazipur',
        'Gonda', 'Gorakhpur', 'Greater Noida', 'Hapur', 'Hardoi', 'Hathras', 'Jaunpur',
        'Jhansi', 'Kanpur', 'Kasganj', 'Lakhimpur', 'Lalitpur', 'Lucknow', 'Mainpuri',
        'Mathura', 'Mau', 'Meerut', 'Mirzapur', 'Modinagar', 'Moradabad', 'Mughalsarai',
        'Muzaffarnagar', 'Noida', 'Orai', 'Pilibhit', 'Pratapgarh', 'Prayagraj', 'Raebareli',
        'Rampur', 'Saharanpur', 'Sambhal', 'Shahjahanpur', 'Shamli', 'Sitapur', 'Sultanpur',
        'Unnao', 'Varanasi',
    ],
    'Uttarakhand': [
        'Almora', 'Bageshwar', 'Bazpur', 'Champawat', 'Dehradun', 'Gopeshwar', 'Haldwani',
        'Haridwar', 'Jaspur', 'Joshimath', 'Kashipur', 'Khatima', 'Kotdwar', 'Manglaur',
        'Mussoorie', 'Nainital', 'Pauri', 'Pithoragarh', 'Ramnagar', 'Rishikesh', 'Roorkee',
        'Rudraprayag', 'Rudrapur', 'Sitarganj', 'Srinagar', 'Tanakpur', 'Tehri', 'Uttarkashi',
    ],
    'West Bengal': [
        'Alipurduar', 'Arambagh', 'Asansol', 'Baharampur', 'Bally', 'Balurghat', 'Bankura',
        'Baranagar', 'Barasat', 'Barrackpore', 'Basirhat', 'Bhatpara', 'Bolpur', 'Bongaon',
        'Bardhaman', 'Chinsurah', 'Cooch Behar', 'Darjeeling', 'Durgapur', 'English Bazar',
        'Habra', 'Haldia', 'Howrah', 'Jalpaiguri', 'Jhargram', 'Kalimpong', 'Kalyani',
        'Kamarhati', 'Kharagpur', 'Kolkata', 'Krishnanagar', 'Madhyamgram', 'Malda',
        'Medinipur', 'Nabadwip', 'Naihati', 'Panihati', 'Purulia', 'Raiganj',
        'Rajarhat Gopalpur', 'Ranaghat', 'Serampore', 'Siliguri', 'Suri', 'Tamluk', 'Titagarh',
    ],
}


def resolve_india_state(state_name: str) -> str:
    """Return canonical state name matching state_name case-insensitively, or ''."""
    if not state_name:
        return ''
    target = state_name.strip().lower()
    for state in INDIA_STATES:
        if state.lower() == target:
            return state
    return ''


def get_cities_for_state(state_name: str, district_name: str = '') -> list[str]:
    """Return sorted deduplicated cities/towns for an Indian state."""
    canonical_state = resolve_india_state(state_name)
    if not canonical_state:
        return []
    cities = set(INDIA_CITIES_BY_STATE.get(canonical_state, []))
    # Ensure district headquarters / names are also selectable as towns/cities
    cities.update(INDIA_DISTRICTS_BY_STATE.get(canonical_state, []))
    if district_name and district_name.strip():
        cities.add(district_name.strip())
    return sorted(cities, key=str.lower)


def get_india_locations(state_name: str = '', district_name: str = '') -> dict:
    """Return India-only location metadata (full dataset or filtered by state)."""
    if state_name:
        canonical_state = resolve_india_state(state_name)
        if not canonical_state:
            return {
                'country': INDIA_COUNTRY,
                'state': state_name.strip(),
                'districts': [],
                'cities': [],
            }
        return {
            'country': INDIA_COUNTRY,
            'state': canonical_state,
            'districts': INDIA_DISTRICTS_BY_STATE.get(canonical_state, []),
            'cities': get_cities_for_state(canonical_state, district_name),
        }

    cities_by_state = {
        state: get_cities_for_state(state)
        for state in INDIA_STATES
    }
    return {
        'country': INDIA_COUNTRY,
        'states': INDIA_STATES,
        'districts_by_state': INDIA_DISTRICTS_BY_STATE,
        'cities_by_state': cities_by_state,
    }
