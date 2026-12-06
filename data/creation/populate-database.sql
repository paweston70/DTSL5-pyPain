/*
	populate-database.sql
		This script was written specifically to generate the values that will be stored in the Lookup Lists in
		the application.
	Usage:
		sqlite3.exe pain.db < populate-database.sql
	Notes:
		This is a simple insert for the lookup lists used in the application.
*/


/*
	LookupQuestionType
	This is the list of types of question that can be asked. Each of these values will be handled by the
	GUI handler for the web-based interface.
*/

INSERT INTO
	LookupQuestionType(LookupValue, IsDeleted)
VALUES
	('Boolean',0),
	('Date',0),
	('DateTime',0),
	('Decimal',0),
	('Integer',0),
	('List',0),
	('MultiList',0),
	('Slider',0),
	('Story',0),
	('String',0),
	('Time',0);


/*
	LookupSpecialty
	This is the national code list for specialties, as designated by the Royal Colleges (See: 
	https://www.datadictionary.nhs.uk/attributes/main_specialty_code.html?hl=specialty). It contains the
	name of the specialty and its associated national specialty code in a 'Name [code]' format.
*/

INSERT INTO 
	LookupSpecialty(LookupValue, IsDeleted)
VALUES
	('General Surgery [100]',0),
	('Urology [101]',0),
	('Vascular Surgery [107]',0),
	('Trauma and Orthopaedics [110]',0),
	('Ear Nose and Throat [120]',0),
	('Ophthalmology [130]',0),
	('Oral Surgery [140]',0),
	('Restorative Dentistry [141]',0),
	('Paediatric Dentistry [142]',0),
	('Orthodontics [143]',0),
	('Oral and Maxillofacial Surgery [145]',0),
	('Endodontics [146]',0),
	('Periodontics [147]',0),
	('Prosthodontics [148]',0),
	('Surgical Dentistry [149]',0),
	('Neurosurgery [150]',0),
	('Plastic Surgery [160]',0),
	('Cardiothoracic Surgery [170]',0),
	('Paediatric Surgery [171]',0),
	('Emergency Medicine [180]',0),
	('Anaesthetics [190]',0),
	('Intensive Care Medicine [192]',0),
	('Aviation and Space Medicine [200]',0),
	('General Internal Medicine [300]',0),
	('Gastroenterology [301]',0),
	('Endocrinology and Diabetes [302]',0),
	('Clinical Haematology [303]',0),
	('Clinical Physiology [304]',0),
	('Clinical Pharmacology [305]',0),
	('Audio Vestibular Medicine [310]',0),
	('Clinical Genetics [311]',0),
	('Clinical Immunology [313]',0),
	('Rehabilitation Medicine [314]',0),
	('Palliative Medicine [315]',0),
	('Allergy [317]',0),
	('Cardiology [320]',0),
	('Paediatric Cardiology [321]',0),
	('Sport and Exercise Medicine [325]',0),
	('Acute Internal Medicine [326]',0),
	('Dermatology [330]',0),
	('Respiratory Medicine [340]',0),
	('Infectious Diseases [350]',0),
	('Tropical Medicine [352]',0),
	('Genitourinary Medicine [360]',0),
	('Renal Medicine [361]',0),
	('Medical Oncology [370]',0),
	('Nuclear Medicine [371]',0),
	('Neurology [400]',0),
	('Clinical Neurophysiology [401]',0),
	('Rheumatology [410]',0),
	('Paediatrics [420]',0),
	('Paediatric Neurology [421]',0),
	('Geriatric Medicine [430]',0),
	('Dental Medicine [450]',0),
	('Special Care Dentistry [451]',0),
	('Medical Ophthalmology [460]',0),
	('Obstetrics and Gynaecology National Code [500]',0),
	('Obstetrics [501]',0),
	('Gynaecology [502]',0),
	('Community Sexual and Reproductive Health [504]',0),
	('Midwifery [560]',0),
	('General Medical Practice [600]',0),
	('General Dental Practice [601]',0),
	('Learning Disability [700]',0),
	('Adult Mental Illness [710]',0),
	('Child and Adolescent Psychiatry [711]',0),
	('Forensic Psychiatry [712]',0),
	('Medical Psychotherapy [713]',0),
	('Old Age Psychiatry [715]',0),
	('Clinical Oncology [800]',0),
	('Radiology [810]',0),
	('General Pathology [820]',0),
	('Blood Transfusion [821]',0),
	('Chemical Pathology [822]',0),
	('Haematology [823]',0),
	('Histopathology [824]',0),
	('Immunopathology [830]',0),
	('Medical Microbiology and Virology [831]',0),
	('Medical Microbiology [833]',0),
	('Medical Virology [834]',0),
	('Community Medicine [900]',0),
	('Occupational Medicine [901]',0),
	('Community Health Services Dental [902]',0),
	('Public Health Medicine [903]',0),
	('Public Health Dental [904]',0),
	('Nursing [950]',0),
	('Allied Health Professional [960]',0);


