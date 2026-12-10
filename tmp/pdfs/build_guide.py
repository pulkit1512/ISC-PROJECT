from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from pathlib import Path
OUT=Path('output/pdf/SecureMed_AI_Three_Person_Presentation.pdf')
c=canvas.Canvas(str(OUT),pagesize=(595,842));c.setTitle('SecureMed AI | Three-person pipeline presentation');c.setAuthor('SecureMed AI project team')
navy=HexColor('#15343e');teal=HexColor('#137b70');muted=HexColor('#546973')
style=ParagraphStyle('body',fontName='Helvetica',fontSize=11,leading=16,textColor=navy)
y=0

def para(text,size=11,color=navy,space=12):
 global y
 st=ParagraphStyle('p',parent=style,fontSize=size,leading=size*1.43,textColor=color)
 p=Paragraph(text,st);w,h=p.wrap(499,700)
 assert y-h>55,(text[:70],y,h)
 p.drawOn(c,48,y-h);y-=h+space

def start(num,kicker,title,subtitle):
 global y
 c.setFillColor(navy);c.rect(0,812,595,30,fill=1,stroke=0)
 c.setFillColor(white);c.setFont('Helvetica',9);c.drawString(48,823,'SECUREMED AI / COLLEGE PRESENTATION GUIDE')
 c.setFillColor(teal);c.setFont('Helvetica-Bold',10);c.drawString(48,778,kicker)
 y=750;para(title,26,space=8);para(subtitle,11,muted,space=22)
 c.setStrokeColor(HexColor('#d8e4e5'));c.line(48,48,547,48)
 c.setFillColor(muted);c.setFont('Helvetica',8);c.drawString(48,32,'Educational demonstration | Fictional patient identities only');c.drawRightString(547,32,str(num))
def h(t):para(t,14,teal,7)
def end():c.showPage()
def box(t,sub):
 global y
 c.setFillColor(HexColor('#edf6f3'));c.roundRect(48,y-48,499,48,8,fill=1,stroke=0)
 c.setFillColor(navy);c.setFont('Helvetica-Bold',11);c.drawString(62,y-18,t)
 c.setFont('Helvetica',9);c.drawString(62,y-35,sub);y-=48

def arrow():
 global y
 c.setStrokeColor(teal);c.line(297,y-3,297,y-15);c.line(293,y-11,297,y-15);c.line(301,y-11,297,y-15);y-=20

start(1,'TEAM PLAN / 8-10 MINUTES','SecureMed AI','AI-assisted chest X-ray classification with encrypted patient records')
h('The project in one sentence')
para('SecureMed combines two trained image-classification models with a website that controls who can access patient records and stores saved medical data in encrypted form.')
h('Person 1 / Problem statement / about 2 minutes')
para('<b>Explain why we built it.</b> Introduce the image-classification task, the privacy problem, the objectives, and the limits of a college prototype. Use page 2.')
h('Person 2 / Core idea / about 3 minutes')
para('<b>Explain what makes it work.</b> Describe the training pipeline, Custom CNN and ResNet18, the application architecture, and the security mechanisms. Use pages 3-4.')
h('Person 3 / Working and demonstration / about 3 minutes')
para('<b>Show the complete user journey.</b> Move from sign-in to patient details, upload, prediction, optional encrypted save, record retrieval, and admin monitoring. Use page 5.')
h('One running example for all three speakers')
para('Use the fictional patient <b>Alex Morgan, age 25</b>, and a public, de-identified sample X-ray. Person 1 introduces Alex as the example; Person 2 explains the processing; Person 3 demonstrates the same workflow.')
h('Presentation order')
para('Problem and objectives <b>→</b> model and security design <b>→</b> live working <b>→</b> questions. Page 6 contains short answers for the viva.')
para('Keep the explanation focused on what is implemented. A predicted dataset class is not a medical diagnosis, and a model score is not a calibrated probability of disease.',10,muted)
end()
start(2,'PERSON 1 / PROBLEM STATEMENT','Why did we build this?','Goal: explain the need before discussing algorithms or code.')
h('Opening script')
para('"Our project is SecureMed AI. It explores two related questions: how can a trained model classify a chest X-ray, and how can a website handle the associated patient records securely? We built an educational application that brings both parts into one workflow."')
h('The problem has two parts')
para('<b>1. Image classification:</b> We want to assign an uploaded chest X-ray to one of the dataset classes: NORMAL or PNEUMONIA. The challenge is learning useful image patterns rather than writing manual rules for every image.')
para('<b>2. Information security:</b> Images, patient details, and saved predictions should not be available to every logged-in account. Password storage, record ownership, encryption, and an audit trail are needed around the prediction system.')
h('Our objectives')
para('• Provide a simple website for registration, patient details, image upload, and prediction.<br/>• Allow a choice between a Custom CNN and ResNet18.<br/>• Save a record only when the patient explicitly chooses to save it.<br/>• Protect stored medical data and restrict access to the owning patient.<br/>• Give the administrator account-management and monitoring tools.')
h('Scope: what we are demonstrating')
para('"We use fictional patient identities and de-identified sample images. The application demonstrates machine learning and information-security concepts; it does not replace a radiologist or provide a clinically validated diagnosis."')
h('Hand over to Person 2')
para('"Now that the problem is clear, the next speaker will explain the two models and the security design behind our solution."',11,teal)
end()
start(3,'PERSON 2 / CORE IDEA','Two pipelines, one application','Explain training separately from what happens when someone uses the website.')
h('A. Model preparation / performed before deployment')
box('Kaggle chest X-ray dataset','NORMAL and PNEUMONIA classes; training, validation and test data');arrow()
box('Prepare images and train the models','Custom CNN learns from scratch; ResNet18 uses transfer learning');arrow()
box('Evaluate and save trained checkpoints','Validation supports model selection; test data evaluates held-out performance');arrow()
box('Deploy the two checkpoint files','The training dataset stays outside the website database')
y-=22
h('B. Website use / prediction time')
para('<b>React + Tailwind interface → FastAPI backend → PyTorch inference.</b> The user selects a model. The server validates the image, converts it to RGB, resizes it to <b>224 × 224</b>, and applies the selected model\'s normalization. The trained model returns a score; its saved threshold determines the output class.')
h('Explain the difference between the models')
para('<b>Custom CNN:</b> Four convolutional blocks learn image features, followed by a classifier that produces one score. It was trained for this project from scratch.<br/><br/><b>ResNet18:</b> A residual network using ImageNet-pretrained visual features and a trained binary classification head. This is transfer learning: reuse an existing representation for a new task.')
para('"The models use the X-ray image only. Symptoms, duration, and medical history are stored as patient information; they are not inputs to the current models."',11,teal)
end()
start(4,'PERSON 2 / CORE IDEA','Security surrounds the model','The backend enforces access; hiding a button is not an authorization check.')
h('Architecture in simple terms')
para('<b>React / Vite / Tailwind:</b> pages, forms, model selection, results, and dashboard.<br/><b>FastAPI:</b> authenticates requests, checks access, validates uploads, and calls inference.<br/><b>PyTorch:</b> loads the selected trained checkpoint and calculates the score.<br/><b>SQLite + SQLAlchemy:</b> stores accounts, sessions, encrypted records, and audit metadata.')
h('Four mechanisms to explain clearly')
para('<b>Authentication:</b> Passwords are stored as Argon2id hashes. At login, the server verifies the password and creates an expiring session using an HttpOnly cookie. Write requests also require a CSRF token.')
para('<b>Authorization:</b> The server checks the session, active-account status, role, and record ownership. Patients access their own records. Public registration cannot create an admin. Admin manages accounts and safe metadata without access to decrypted patient records.')
para('<b>Encryption and integrity:</b> AES-256-GCM encrypts patient details, saved image bytes, and prediction payloads, and detects tampering. The encryption key is supplied separately from the database. SHA-256 checks the recovered image bytes.')
para('<b>Storage and history:</b> A patient-specific keyed lookup identifies duplicate images. The same image can be reused within one account, while new predictions retain separate history. Transactions and profile version checks help prevent accidental conflicting updates.')
h('What is actually stored?')
para('Account and audit metadata are stored as database fields. Medical images are encrypted BLOBs; profile and prediction contents are encrypted payloads. The dataset and model checkpoints are files outside SQLite. Uploading or predicting alone does not create a saved image record.')
h('Hand over to Person 3')
para('"The core idea is to combine image classification with controlled, encrypted record storage. The final speaker will now show this pipeline from the user\'s point of view."',11,teal)
end()
start(5,'PERSON 3 / WORKING + LIVE DEMO','From sign-in to a saved record','Use the fictional example from Person 1 throughout the demonstration.')
steps=[('1. Start on the homepage','Show the project, models, and dataset sections. Click Try it, then sign in or create a patient account.'),('2. Complete patient details','Enter Alex Morgan and fictional details. Optional fields include symptoms, symptom duration, and medical history. Existing details are available under My account.'),('3. Upload and choose a model','Select a de-identified JPEG or PNG and choose Custom CNN or ResNet18. The server checks file contents, size, dimensions, and access.'),('4. Run the prediction','The server preprocesses the image and runs the selected model. Show the output class and pneumonia model score. Explain that this is a research result.'),('5. Save only if requested','Click Save encrypted record. The backend checks ownership, deduplicates the image within the account, encrypts the data, and records the save in the audit trail.'),('6. Retrieve the saved result','Open My account > Saved records. The backend checks ownership again, authenticates and decrypts the record, verifies image integrity, and returns the image and result.'),('7. Show administration','Sign out, then log in as admin using the same sign-in page. Show account activation, storage totals, model-file availability, activity counts, and audit filters.')]
for title,body in steps:
 h(title);para(body,10.5,space=10)
para('Closing line: "We have demonstrated the complete workflow: validated image input, model inference, explicit encrypted saving, authorized retrieval, and administrative monitoring."',11,teal)
end()
start(6,'ALL THREE SPEAKERS / VIVA NOTES','Questions your professor may ask','Keep answers short, precise, and tied to the implemented project.')
qa=[('Why use two models?','To compare a custom network trained from scratch with a transfer-learning approach using ResNet18. The user can select either model.'),('Are hashing and encryption the same?','No. Password hashing supports verification without storing a recoverable password. Encryption protects medical data while allowing authorized decryption with a key.'),('Does the administrator see every X-ray?','No. Admin manages accounts and operational metadata. The patient endpoints do not grant admin access to decrypted medical records.'),('Do you store the whole Kaggle dataset in SQLite?','No. It is used for training and evaluation outside SQLite. Only explicitly saved patient images enter the record database.'),('What happens if someone changes an encrypted record?','AES-GCM authentication rejects altered ciphertext. The system also verifies the SHA-256 fingerprint of recovered image bytes.'),('Is the model score a diagnosis?','No. It is an image-classification score for the dataset task. It is not a calibrated medical probability or a clinical decision.'),('What are the current limitations?','This is a fictional-data prototype. Render Free uses temporary local storage, so records may disappear after restarts. Unsaved prediction drafts expire after ten minutes; models can make classification errors.')]
for q,a in qa:h(q);para(a,10.5,space=10)
para('<b>Before presenting:</b> Open the deployed site early, prepare fictional records and sample images, and keep the local application ready. Use measured results from the notebook if asked about accuracy; do not claim a medical success rate.',10,muted,space=10)
para('Project basis: research_support.py; website/api.py; website/database.py; website/src; SecureMed_AI.ipynb. Prepared from the project source on 19 November 2026.',8,muted)
end();c.save();print(OUT.resolve())
