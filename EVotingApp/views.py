# from django.conf import settings
# import re

# from django.shortcuts import render
# from django.template import RequestContext
# from django.contrib import messages
# import pymysql
# from django.http import HttpResponse
# from django.core.files.storage import FileSystemStorage
# import os
# # from keras.utils.np_utils import to_categorical
# from tensorflow.keras.utils import to_categorical

# from keras.layers import  MaxPooling2D
# from keras.layers import Dense, Dropout, Activation, Flatten
# from keras.layers import Convolution2D
# from keras.models import Sequential
# from keras.models import model_from_json
# from Blockchain import *
# from Block import *
# from datetime import date
# import cv2
# import numpy as np
# import pyaes, pbkdf2, binascii, os, secrets
# import base64

# global load_model
# load_model = 0
# global classifier

# blockchain = Blockchain()
# if os.path.exists('blockchain_contract.txt'):
#     with open('blockchain_contract.txt', 'rb') as fileinput:
#         blockchain = pickle.load(fileinput)
#     fileinput.close()

# names = ['Azizullah Karimi', 'Hasibullah Atayi', 'khushhal Qasimyar', 'Nazif Mal',
#          'pacha khan khogyani', 'Ramin paikar', 'SayedAhmad Seyar sawiz', 'Venket Rao', 'wahidullah Bdri', 'yahya Maqsidi']

# face_detection = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')


# def getKey(): #generating key with PBKDF2 for AES
#     password = "s3cr3t*c0d3"
#     passwordSalt = '76895'
#     key = pbkdf2.PBKDF2(password, passwordSalt).read(32)
#     return key

# def encrypt(plaintext): #AES data encryption
#     aes = pyaes.AESModeOfOperationCTR(getKey(), pyaes.Counter(31129547035000047302952433967654195398124239844566322884172163637846056248223))
#     ciphertext = aes.encrypt(plaintext)
#     return ciphertext

# def decrypt(enc): #AES data decryption
#     aes = pyaes.AESModeOfOperationCTR(getKey(), pyaes.Counter(31129547035000047302952433967654195398124239844566322884172163637846056248223))
#     decrypted = aes.decrypt(enc)
#     return decrypted


# def AddParty(request):
#     if request.method == 'GET':
#        return render(request, 'AddParty.html', {})

# def index(request):
#     if request.method == 'GET':
#        return render(request, 'index.html', {})

# def Login(request):
#     if request.method == 'GET':
#        return render(request, 'Login.html', {})

# def CastVote(request):
#     if request.method == 'GET':
#        return render(request, 'CastVote.html', {})
    

# def Register(request):
#     if request.method == 'GET':
#        return render(request, 'Register.html', {})

# def Admin(request):
#     if request.method == 'GET':
#        return render(request, 'Admin.html', {})

# def WebCam(request):
#     if request.method == 'GET':
#         data = str(request)
#         formats, imgstr = data.split(';base64,')
#         imgstr = imgstr[0:(len(imgstr)-2)]
#         data = base64.b64decode(imgstr)
#         with open('E:/TechVeerendras/EVoting/EVotingApp/static/photo/racky.jpg', 'wb') as f:
#             f.write(data)
#         f.close()
#         context= {'data':"done"}
#         return HttpResponse("Image saved")    

# def checkUser(name):
#     flag = 0
#     for i in range(len(blockchain.chain)):
#           if i > 0:
#               b = blockchain.chain[i]
#               data = b.transactions[0]
#               data = base64.b64decode(data)
#               data = str(decrypt(data))
#               data = data[2:len(data)-1]
#               print(data)
#               arr = data.split("#")
#               if arr[0] == name:
#                   flag = 1
#                   break
#     return flag            

# def getOutput(status):
#     output = '<h3><br/>'+status+'<br/><table border=1 align=center>'
#     output+='<tr><th><font size=3 color=black>Candidate Name</font></th>'
#     output+='<th><font size=3 color=black>Party Name</font></th>'
#     output+='<th><font size=3 color=black>Area Name</font></th>'
#     output+='<th><font size=3 color=black>Image</font></th>'
#     output+='<th><font size=3 color=black>Cast Vote Here</font></th></tr>'
#     con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evoting',charset='utf8')
#     with con:
#         cur = con.cursor()
#         cur.execute("select * FROM addparty")
#         rows = cur.fetchall()
#         for row in rows:
#             cname = row[0]
#             pname = str(row[1])
#             area = row[2]
#             image = row[3]
#             output+='<tr><td><font size=3 color=black>'+cname+'</font></td>'
#             output+='<td><font size=3 color=black>'+pname+'</font></td>'
#             output+='<td><font size=3 color=black>'+area+'</font></td>'
#             output+='<td><img src=/static/profiles/'+cname+'.png width=200 height=200></img></td>'
#             output+='<td><a href=\'FinishVote?id='+cname+'\'><font size=3 color=black>Click Here</font></a></td></tr>'
#     output+="</table><br/><br/><br/><br/><br/><br/>"        
#     return output      
    

# def FinishVote(request):
#     if request.method == 'GET':
#         cname = request.GET.get('id', False)
#         voter = ''
#         with open("session.txt", "r") as file:
#             for line in file:
#                 user = line.strip('\n')
#         file.close()
#         today = date.today()
#         data = str(user)+"#"+str(cname)+"#"+str(today)
#         enc = encrypt(str(data))
#         enc = str(base64.b64encode(enc),'utf-8')
#         blockchain.add_new_transaction(enc)
#         hash = blockchain.mine()
#         b = blockchain.chain[len(blockchain.chain)-1]
#         print("Previous Hash : "+str(b.previous_hash)+" Block No : "+str(b.index)+" Current Hash : "+str(b.hash))
#         bc = "Previous Hash : "+str(b.previous_hash)+"<br/>Block No : "+str(b.index)+"<br/>Current Hash : "+str(b.hash)
#         blockchain.save_object(blockchain,'blockchain_contract.txt')
#         context= {'data':'<font size=3 color=black>Your Vote Accepted<br/>'+bc}
#         return render(request, 'UserScreen.html', context)
    

# def ValidateUser(request):
#     if request.method == 'POST':
#         global load_model
#         global classifier
#         user = ''
#         with open("session.txt", "r") as file:
#             for line in file:
#                 user = line.strip('\n')
#         file.close()
#         option = 0
#         status = "unable to predict user"
#         img = cv2.imread('E:/TechVeerendras/EVoting/EVotingApp/static/photo/racky.jpg')
#         faces = face_detection.detectMultiScale(img,scaleFactor=1.1,minNeighbors=5,minSize=(30,30),flags=cv2.CASCADE_SCALE_IMAGE)
#         print("==================="+str(len(faces)))   
#         if len(faces) > 0:
#             if load_model == 0:
#                 with open('model/model.json', "r") as json_file:
#                     loaded_model_json = json_file.read()
#                     classifier = model_from_json(loaded_model_json)
#                 classifier.load_weights("model/model_weights.h5")
#                 classifier._make_predict_function()   
#                 print(classifier.summary())
#                 load_model = 1
#             faces = sorted(faces, reverse=True,key=lambda x: (x[2] - x[0]) * (x[3] - x[1]))[0]
#             (fX, fY, fW, fH) = faces
#             roi = img[fY:fY + fH, fX:fX + fW]
#             img = cv2.resize(roi, (64,64))
#             im2arr = np.array(img)
#             im2arr = im2arr.reshape(1,64,64,3)
#             img = np.asarray(im2arr)
#             img = img.astype('float32')
#             img = img/255
#             preds = classifier.predict(img)
#             predict = np.argmax(preds)
#             name = names[predict]
#             name = name.lower()
#             print(name)
#             flag = checkUser(user)
#             if flag == 0:
#                 if user in name:
#                     status = "User Validated as "+name
#                     option = 1
#                 else:
#                     status = "<h3><font size='3' color='black'>Unable to predict. Please retry"
#             else:
#                 status = "<font size='3' color='black'>You already casted your vote"
#         else:
#             status = "<font size='3' color='black'>unable to detect face"
                
#         if option == 1:
#             output = getOutput(status)
#             context= {'data':output}
#             return render(request, 'VotePage.html', context)
#         else:
#             context= {'data':status}
#             return render(request, 'UserScreen.html', context)

# def getCount(name):
#     count = 0
#     for i in range(len(blockchain.chain)):
#           if i > 0:
#               b = blockchain.chain[i]
#               data = b.transactions[0]
#               data = base64.b64decode(data)
#               data = str(decrypt(data))
#               data = data[2:len(data)-1]
#               arr = data.split("#")
#               if arr[1] == name:
#                   count = count + 1
#                   break
#     return count

# def ViewVotes(request):
#     if request.method == 'GET':
#         output = '<table border=1 align=center>'
#         output+='<tr><th><font size=3 color=black>Candidate Name</font></th>'
#         output+='<th><font size=3 color=black>Party Name</font></th>'
#         output+='<th><font size=3 color=black>Area Name</font></th>'
#         output+='<th><font size=3 color=black>Image</font></th>'
#         output+='<th><font size=3 color=black>Vote Count</font></th>'
#         con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evoting',charset='utf8')
#         with con:
#             cur = con.cursor()
#             cur.execute("select * FROM addparty")
#             rows = cur.fetchall()
#             for row in rows:
#                 cname = row[0]
#                 count = getCount(cname)
#                 pname = str(row[1])
#                 area = row[2]
#                 image = row[3]
#                 output+='<tr><td><font size=3 color=black>'+cname+'</font></td>'
#                 output+='<td><font size=3 color=black>'+pname+'</font></td>'
#                 output+='<td><font size=3 color=black>'+area+'</font></td>'
#                 output+='<td><img src=/static/profiles/'+cname+'.png width=200 height=200></img></td>'
#                 output+='<td><font size=3 color=black>'+str(count)+'</font></td></tr>'
#         output+="</table><br/><br/><br/><br/><br/><br/>"        
#         context= {'data':output}
#         return render(request, 'ViewVotes.html', context)    
   
    
# # def ViewParty(request):
# #     if request.method == 'GET':
# #         output = '<table border=1 align=center>'
# #         output+='<tr><th><font size=3 color=black>Candidate Name</font></th>'
# #         output+='<th><font size=3 color=black>Party Name</font></th>'
# #         output+='<th><font size=3 color=black>Area Name</font></th>'
# #         output+='<th><font size=3 color=black>Image</font></th>'
# #         con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evoting',charset='utf8')
# #         with con:
# #             cur = con.cursor()
# #             cur.execute("select * FROM addparty")
# #             rows = cur.fetchall()
# #             for row in rows:
# #                 cname = row[0]
# #                 pname = str(row[1])
# #                 area = row[2]
# #                 image = row[3]
# #                 output+='<tr><td><font size=3 color=black>'+cname+'</font></td>'
# #                 output+='<td><font size=3 color=black>'+pname+'</font></td>'
# #                 output+='<td><font size=3 color=black>'+area+'</font></td>'
# #                 output+='<td><img src=/static/profiles/'+cname+'.png width=200 height=200></img></td></tr>'
# #         output+="</table><br/><br/><br/><br/><br/><br/>"        
# #         context= {'data':output}
# #         return render(request, 'ViewParty.html', context)    

# def ViewParty(request):
#     if request.method == 'GET':
#         output = '<table border=1 align=center>'
#         output += '<tr><th><font size=3 color=black>Candidate Name</font></th>'
#         output += '<th><font size=3 color=black>Party Name</font></th>'
#         output += '<th><font size=3 color=black>Area Name</font></th>'
#         output += '<th><font size=3 color=black>Image</font></th>'

#         try:
#             con = pymysql.connect(host='127.0.0.1', port=3306, user='root', password='root', database='evoting', charset='utf8')
#         except Exception as e:
#             context = {'data': f"<font size=3 color='red'>Database connection failed: {e}. Please start MySQL or check DB settings.</font>"}
#             return render(request, 'ViewParty.html', context)

#         with con:
#             cur = con.cursor()
#             cur.execute("select * FROM addparty")
#             rows = cur.fetchall()
#             for row in rows:
#                 cname = row[0]
#                 pname = str(row[1])
#                 area = row[2]
#                 output += '<tr><td><font size=3 color=black>' + cname + '</font></td>'
#                 output += '<td><font size=3 color=black>' + pname + '</font></td>'
#                 output += '<td><font size=3 color=black>' + area + '</font></td>'
#                 # use /media/ path because uploads are stored in MEDIA_ROOT/profiles
#                 output += '<td><img src="/media/profiles/' + cname + '.png" width=200 height=200></img></td></tr>'

#         output += "</table><br/><br/><br/><br/><br/><br/>"
#         context = {'data': output}
#         return render(request, 'ViewParty.html', context)


# # def AddPartyAction(request):
# #     if request.method == 'POST':
# #       cname = request.POST.get('t1', False)
# #       pname = request.POST.get('t2', False)
# #       area = request.POST.get('t3', False)
# #       myfile = request.FILES['t4']

# #       fs = FileSystemStorage()
# #       filename = fs.save('E:/TechVeerendras/EVoting/EVotingApp/static/profiles/'+cname+'.png', myfile)
      
# #       db_connection = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evoting',charset='utf8')
# #       db_cursor = db_connection.cursor()
# #       student_sql_query = "INSERT INTO addparty(candidatename,partyname,areaname,image) VALUES('"+cname+"','"+pname+"','"+area+"','"+cname+"')"
# #       db_cursor.execute(student_sql_query)
# #       db_connection.commit()
# #       print(db_cursor.rowcount, "Record Inserted")
# #       if db_cursor.rowcount == 1:
# #        context= {'data':'Party Details Added'}
# #        return render(request, 'AddParty.html', context)
# #       else:
# #        context= {'data':'Error in adding party details'}
# #        return render(request, 'AddParty.html', context)    


# def AddPartyAction(request):
#     if request.method == 'POST':
#         cname = request.POST.get('t1', False)
#         pname = request.POST.get('t2', False)
#         area = request.POST.get('t3', False)
#         myfile = request.FILES.get('t4', None)

#         # sanitize filename
#         safe_name = re.sub(r'[^A-Za-z0-9_.-]', '_', str(cname))
#         upload_relpath = f'profiles/{safe_name}.png'

#         # save into MEDIA_ROOT/profiles
#         fs = FileSystemStorage(location=settings.MEDIA_ROOT)
#         try:
#             filename = fs.save(upload_relpath, myfile)
#         except Exception as e:
#             context = {'data': f'Error saving file: {e}'}
#             return render(request, 'AddParty.html', context)

#         # insert into DB using parameterized query
#         try:
#             db_connection = pymysql.connect(host='127.0.0.1', port=3306, user='root', password='root', database='evoting', charset='utf8')
#             with db_connection:
#                 db_cursor = db_connection.cursor()
#                 student_sql_query = "INSERT INTO addparty(candidatename,partyname,areaname,image) VALUES (%s,%s,%s,%s)"
#                 db_cursor.execute(student_sql_query, (cname, pname, area, safe_name))
#                 db_connection.commit()
#                 inserted = db_cursor.rowcount
#         except Exception as e:
#             context = {'data': f'Database error: {e}'}
#             return render(request, 'AddParty.html', context)

#         if inserted == 1:
#             context = {'data': 'Party Details Added'}
#             return render(request, 'AddParty.html', context)
#         else:
#             context = {'data': 'Error in adding party details'}
#             return render(request, 'AddParty.html', context)

#     # if GET or other, just render form
#     return render(request, 'AddParty.html', {})


# # def Signup(request):
# #     if request.method == 'POST':
# #       username = request.POST.get('username', False)
# #       password = request.POST.get('password', False)
# #       contact = request.POST.get('contact', False)
# #       email = request.POST.get('email', False)
# #       address = request.POST.get('address', False)
# #       myfile = request.FILES['image']

# #       fs = FileSystemStorage()
# #       filename = fs.save('E:/TechVeerendras/EVoting/EVotingApp/static/profiles/'+username+'.png', myfile)
      
# #       db_connection = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evoting',charset='utf8')
# #       db_cursor = db_connection.cursor()
# #       student_sql_query = "INSERT INTO register(username,password,contact,email,address) VALUES('"+username+"','"+password+"','"+contact+"','"+email+"','"+address+"')"
# #       db_cursor.execute(student_sql_query)
# #       db_connection.commit()
# #       print(db_cursor.rowcount, "Record Inserted")
# #       if db_cursor.rowcount == 1:
# #        context= {'data':'Signup Process Completed'}
# #        return render(request, 'Register.html', context)
# #       else:
# #        context= {'data':'Error in signup process'}
# #        return render(request, 'Register.html', context)

# def Signup(request):
#     if request.method == 'POST':
#         username = request.POST.get('username', False)
#         password = request.POST.get('password', False)
#         contact = request.POST.get('contact', False)
#         email = request.POST.get('email', False)
#         address = request.POST.get('address', False)
#         myfile = request.FILES.get('image', None)

#         # sanitize filename and save to MEDIA_ROOT/profiles
#         safe_name = re.sub(r'[^A-Za-z0-9_.-]', '_', str(username))
#         upload_relpath = f'profiles/{safe_name}.png'
#         fs = FileSystemStorage(location=settings.MEDIA_ROOT)
#         try:
#             filename = fs.save(upload_relpath, myfile)
#         except Exception as e:
#             context = {'data': f'Error saving file: {e}'}
#             return render(request, 'Register.html', context)

#         # store user in DB with parameterized query
#         try:
#             db_connection = pymysql.connect(host='127.0.0.1', port=3306, user='root', password='root', database='evoting', charset='utf8')
#             with db_connection:
#                 db_cursor = db_connection.cursor()
#                 student_sql_query = "INSERT INTO register(username,password,contact,email,address) VALUES (%s,%s,%s,%s,%s)"
#                 db_cursor.execute(student_sql_query, (username, password, contact, email, address))
#                 db_connection.commit()
#                 inserted = db_cursor.rowcount
#         except Exception as e:
#             context = {'data': f'Database error: {e}'}
#             return render(request, 'Register.html', context)

#         if inserted == 1:
#             context = {'data': 'Signup Process Completed'}
#             return render(request, 'Register.html', context)
#         else:
#             context = {'data': 'Error in signup process'}
#             return render(request, 'Register.html', context)

#     return render(request, 'Register.html', {})


# # def AdminLogin(request):
# #     if request.method == 'POST':
# #         username = request.POST.get('username', False)
# #         password = request.POST.get('password', False)
# #         if username == 'admin' and password == 'admin':
# #             file = open('session.txt','w')
# #             file.write(username)
# #             file.close()
# #             context= {'data':'Welcome '+username}
# #             return render(request, 'AdminScreen.html', context)
# #         if status == 'none':
# #             context= {'data':'Invalid login details'}
# #             return render(request, 'Admin.html', context)

# def AdminLogin(request):
#     if request.method == 'POST':
#         username = request.POST.get('username', False)
#         password = request.POST.get('password', False)

#         # ensure status is always defined (safe)
#         status = 'none'

#         if username == 'admin' and password == 'admin':
#             with open('session.txt', 'w') as file:
#                 file.write(username)
#             context = {'data': 'Welcome ' + username}
#             return render(request, 'AdminScreen.html', context)

#         # invalid login
#         context = {'data': 'Invalid login details'}
#         return render(request, 'Admin.html', context)

#     # GET or other methods -> show login page
#     return render(request, 'Admin.html', {})


# def UserLogin(request):
#     if request.method == 'POST':
#         username = request.POST.get('username', False)
#         password = request.POST.get('password', False)
#         status = 'none'
#         con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evoting',charset='utf8')
#         with con:
#             cur = con.cursor()
#             cur.execute("select * FROM register")
#             rows = cur.fetchall()
#             for row in rows:
#                 if row[0] == username and row[1] == password:
#                     status = 'success'
#                     break
#         if status == 'success':
#             file = open('session.txt','w')
#             file.write(username)
#             file.close()
#             context= {'data':'Welcome '+username}
#             return render(request, 'UserScreen.html', context)
#         if status == 'none':
#             context= {'data':'Invalid login details'}
#             return render(request, 'Login.html', context)





        
            
#--------------------------------------------------------------------------------

from django.conf import settings
import re
from django.shortcuts import render
from django.template import RequestContext
from django.contrib import messages
from django.http import HttpResponse
from django.core.files.storage import FileSystemStorage
import os

# ML / CV imports (kept)
# from keras.utils.np_utils import to_categorical
from tensorflow.keras.utils import to_categorical
from keras.layers import MaxPooling2D
from keras.layers import Dense, Dropout, Activation, Flatten
from keras.layers import Convolution2D
from keras.models import Sequential
from keras.models import model_from_json

from Blockchain import *
from Block import *
from datetime import date
import cv2
import numpy as np
import pyaes, pbkdf2, binascii, os, secrets
import base64

# ORM models
# from .models import AddParty, Register

# alias models to avoid name collisions with view functions
from .models import AddParty as AddPartyModel, Register as RegisterModel


global load_model
load_model = 0
global classifier

blockchain = Blockchain()
if os.path.exists('blockchain_contract.txt'):
    with open('blockchain_contract.txt', 'rb') as fileinput:
        blockchain = pickle.load(fileinput)
    fileinput.close()

names = ['Azizullah Karimi', 'Hasibullah Atayi', 'khushhal Qasimyar', 'Nazif Mal',
         'pacha khan khogyani', 'Ramin paikar', 'SayedAhmad Seyar sawiz', 'Venket Rao', 'wahidullah Bdri', 'yahya Maqsidi']

face_detection = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')


def getKey():  # generating key with PBKDF2 for AES
    password = "s3cr3t*c0d3"
    passwordSalt = '76895'
    key = pbkdf2.PBKDF2(password, passwordSalt).read(32)
    return key


def encrypt(plaintext):  # AES data encryption
    aes = pyaes.AESModeOfOperationCTR(getKey(),
                                      pyaes.Counter(31129547035000047302952433967654195398124239844566322884172163637846056248223))
    ciphertext = aes.encrypt(plaintext)
    return ciphertext


def decrypt(enc):  # AES data decryption
    aes = pyaes.AESModeOfOperationCTR(getKey(),
                                      pyaes.Counter(31129547035000047302952433967654195398124239844566322884172163637846056248223))
    decrypted = aes.decrypt(enc)
    return decrypted


def add_party_view(request):

    ...
    if request.method == 'GET':
        return render(request, 'AddParty.html', {})


def index(request):
    if request.method == 'GET':
        return render(request, 'index.html', {})


def Login(request):
    if request.method == 'GET':
        return render(request, 'Login.html', {})


def CastVote(request):
    if request.method == 'GET':
        return render(request, 'CastVote.html', {})

def register_view(request):
    ...
    if request.method == 'GET':
        return render(request, 'Register.html', {})


def Admin(request):
    if request.method == 'GET':
        return render(request, 'Admin.html', {})


def WebCam(request):
    if request.method == 'GET':
        data = str(request)
        formats, imgstr = data.split(';base64,')
        imgstr = imgstr[0:(len(imgstr) - 2)]
        data = base64.b64decode(imgstr)
        with open(os.path.join(settings.MEDIA_ROOT, 'photo', 'racky.jpg'), 'wb') as f:
            f.write(data)
        context = {'data': "done"}
        return HttpResponse("Image saved")


def checkUser(name):
    flag = 0
    for i in range(len(blockchain.chain)):
        if i > 0:
            b = blockchain.chain[i]
            data = b.transactions[0]
            data = base64.b64decode(data)
            data = str(decrypt(data))
            data = data[2:len(data) - 1]
            print(data)
            arr = data.split("#")
            if arr[0] == name:
                flag = 1
                break
    return flag


def getOutput(status):
    output = '<h3><br/>' + status + '<br/><table border=1 align=center>'
    output += '<tr><th><font size=3 color=black>Candidate Name</font></th>'
    output += '<th><font size=3 color=black>Party Name</font></th>'
    output += '<th><font size=3 color=black>Area Name</font></th>'
    output += '<th><font size=3 color=black>Image</font></th>'
    output += '<th><font size=3 color=black>Cast Vote Here</font></th></tr>'

    rows = AddPartyModel.objects.all()
    for row in rows:
        cname = row.candidatename
        pname = row.partyname or ''
        area = row.areaname or ''
        img_path = row.image or f'profiles/{cname}.png'
        output += '<tr><td><font size=3 color=black>' + cname + '</font></td>'
        output += '<td><font size=3 color=black>' + pname + '</font></td>'
        output += '<td><font size=3 color=black>' + area + '</font></td>'
        output += f'<td><img src="/media/{img_path}" width=200 height=200></img></td>'
        output += '<td><a href=\'FinishVote?id=' + cname + '\'><font size=3 color=black>Click Here</font></a></td></tr>'

    output += "</table><br/><br/><br/><br/><br/><br/>"
    return output


def FinishVote(request):
    if request.method == 'GET':
        cname = request.GET.get('id', False)
        voter = ''
        with open("session.txt", "r") as file:
            for line in file:
                user = line.strip('\n')
        file.close()
        today = date.today()
        data = str(user) + "#" + str(cname) + "#" + str(today)
        enc = encrypt(str(data))
        enc = str(base64.b64encode(enc), 'utf-8')
        blockchain.add_new_transaction(enc)
        hash = blockchain.mine()
        b = blockchain.chain[len(blockchain.chain) - 1]
        print("Previous Hash : " + str(b.previous_hash) + " Block No : " + str(b.index) + " Current Hash : " + str(b.hash))
        bc = "Previous Hash : " + str(b.previous_hash) + "<br/>Block No : " + str(b.index) + "<br/>Current Hash : " + str(b.hash)
        blockchain.save_object(blockchain, 'blockchain_contract.txt')
        context = {'data': '<font size=3 color=black>Your Vote Accepted<br/>' + bc}
        return render(request, 'UserScreen.html', context)


def ValidateUser(request):
    if request.method == 'POST':
        global load_model
        global classifier
        user = ''
        with open("session.txt", "r") as file:
            for line in file:
                user = line.strip('\n')
        file.close()
        option = 0
        status = "unable to predict user"
        img = cv2.imread(os.path.join(settings.MEDIA_ROOT, 'photo', 'racky.jpg'))
        faces = face_detection.detectMultiScale(img, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30),
                                               flags=cv2.CASCADE_SCALE_IMAGE)
        print("===================" + str(len(faces)))
        if len(faces) > 0:
            if load_model == 0:
                with open('model/model.json', "r") as json_file:
                    loaded_model_json = json_file.read()
                    classifier = model_from_json(loaded_model_json)
                classifier.load_weights("model/model_weights.h5")
                # classifier._make_predict_function()  # not needed for TF2
                print(classifier.summary())
                load_model = 1
            faces = sorted(faces, reverse=True, key=lambda x: (x[2] - x[0]) * (x[3] - x[1]))[0]
            (fX, fY, fW, fH) = faces
            roi = img[fY:fY + fH, fX:fX + fW]
            img = cv2.resize(roi, (64, 64))
            im2arr = np.array(img)
            im2arr = im2arr.reshape(1, 64, 64, 3)
            img = np.asarray(im2arr)
            img = img.astype('float32')
            img = img / 255
            preds = classifier.predict(img)
            predict = np.argmax(preds)
            name = names[predict]
            name = name.lower()
            print(name)
            flag = checkUser(user)
            if flag == 0:
                if user in name:
                    status = "User Validated as " + name
                    option = 1
                else:
                    status = "<h3><font size='3' color='black'>Unable to predict. Please retry"
            else:
                status = "<font size='3' color='black'>You already casted your vote"
        else:
            status = "<font size='3' color='black'>unable to detect face"

        if option == 1:
            output = getOutput(status)
            context = {'data': output}
            return render(request, 'VotePage.html', context)
        else:
            context = {'data': status}
            return render(request, 'UserScreen.html', context)


def getCount(name):
    count = 0
    for i in range(len(blockchain.chain)):
        if i > 0:
            b = blockchain.chain[i]
            data = b.transactions[0]
            data = base64.b64decode(data)
            data = str(decrypt(data))
            data = data[2:len(data) - 1]
            arr = data.split("#")
            if arr[1] == name:
                count = count + 1
                break
    return count


def ViewVotes(request):
    if request.method == 'GET':
        output = '<table border=1 align=center>'
        output += '<tr><th><font size=3 color=black>Candidate Name</font></th>'
        output += '<th><font size=3 color=black>Party Name</font></th>'
        output += '<th><font size=3 color=black>Area Name</font></th>'
        output += '<th><font size=3 color=black>Image</font></th>'
        output += '<th><font size=3 color=black>Vote Count</font></th>'

        rows = AddPartyModel.objects.all()
        for row in rows:
            cname = row.candidatename
            count = getCount(cname)
            pname = row.partyname or ''
            area = row.areaname or ''
            img_path = row.image or f'profiles/{cname}.png'
            output += f'<tr><td><font size=3 color=black>{cname}</font></td>'
            output += f'<td><font size=3 color=black>{pname}</font></td>'
            output += f'<td><font size=3 color=black>{area}</font></td>'
            output += f'<td><img src="/media/{img_path}" width=200 height=200></img></td>'
            output += f'<td><font size=3 color=black>{count}</font></td></tr>'

        output += "</table><br/><br/><br/><br/><br/><br/>"
        context = {'data': output}
        return render(request, 'ViewVotes.html', context)


def ViewParty(request):
    if request.method == 'GET':
        output = '<table border=1 align=center>'
        output += '<tr><th><font size=3 color=black>Candidate Name</font></th>'
        output += '<th><font size=3 color=black>Party Name</font></th>'
        output += '<th><font size=3 color=black>Area Name</font></th>'
        output += '<th><font size=3 color=black>Image</font></th>'

        rows = AddPartyModel.objects.all()
        for row in rows:
            cname = row.candidatename
            pname = row.partyname or ''
            area = row.areaname or ''
            img_path = row.image or f'profiles/{cname}.png'
            output += '<tr><td><font size=3 color=black>' + cname + '</font></td>'
            output += '<td><font size=3 color=black>' + pname + '</font></td>'
            output += '<td><font size=3 color=black>' + area + '</font></td>'
            output += '<td><img src="/media/' + img_path + '" width=200 height=200></img></td></tr>'

        output += "</table><br/><br/><br/><br/><br/><br/>"
        context = {'data': output}
        return render(request, 'ViewParty.html', context)


def AddPartyAction(request):
    if request.method == 'POST':
        cname = request.POST.get('t1', False)
        pname = request.POST.get('t2', False)
        area = request.POST.get('t3', False)
        myfile = request.FILES.get('t4', None)

        safe_name = re.sub(r'[^A-Za-z0-9_.-]', '_', str(cname))
        upload_relpath = f'profiles/{safe_name}.png'

        fs = FileSystemStorage(location=settings.MEDIA_ROOT)
        try:
            filename = fs.save(upload_relpath, myfile)
        except Exception as e:
            context = {'data': f'Error saving file: {e}'}
            return render(request, 'AddParty.html', context)

        # create or update AddParty
        try:
            obj, created = AddPartyModel.objects.update_or_create(
                candidatename=cname,
                defaults={'partyname': pname, 'areaname': area, 'image': filename}
            )
        except Exception as e:
            context = {'data': f'Database error: {e}'}
            return render(request, 'AddParty.html', context)

        context = {'data': 'Party Details Added'}
        return render(request, 'AddParty.html', context)

    return render(request, 'AddParty.html', {})


def Signup(request):
    if request.method == 'POST':
        username = request.POST.get('username', False)
        password = request.POST.get('password', False)
        contact = request.POST.get('contact', False)
        email = request.POST.get('email', False)
        address = request.POST.get('address', False)
        myfile = request.FILES.get('image', None)

        safe_name = re.sub(r'[^A-Za-z0-9_.-]', '_', str(username))
        upload_relpath = f'profiles/{safe_name}.png'
        fs = FileSystemStorage(location=settings.MEDIA_ROOT)
        try:
            filename = fs.save(upload_relpath, myfile)
        except Exception as e:
            context = {'data': f'Error saving file: {e}'}
            return render(request, 'Register.html', context)

        try:
            reg = RegisterModel.objects.create(
                username=username,
                password=password,
                contact=contact,
                email=email,
                address=address,
                image=filename
            )
        except Exception as e:
            context = {'data': f'Database error: {e}'}
            return render(request, 'Register.html', context)

        context = {'data': 'Signup Process Completed'}
        return render(request, 'Register.html', context)

    return render(request, 'Register.html', {})


def AdminLogin(request):
    if request.method == 'POST':
        username = request.POST.get('username', False)
        password = request.POST.get('password', False)

        status = 'none'

        if username == 'admin' and password == 'admin':
            with open('session.txt', 'w') as file:
                file.write(username)
            context = {'data': 'Welcome ' + username}
            return render(request, 'AdminScreen.html', context)

        context = {'data': 'Invalid login details'}
        return render(request, 'Admin.html', context)

    return render(request, 'Admin.html', {})


def UserLogin(request):
    if request.method == 'POST':
        username = request.POST.get('username', False)
        password = request.POST.get('password', False)

        status = 'none'
        try:
            user = RegisterModel.objects.filter(username=username, password=password).first()
            if user:
                status = 'success'
        except Exception:
            status = 'none'

        if status == 'success':
            with open('session.txt', 'w') as file:
                file.write(username)
            context = {'data': 'Welcome ' + username}
            return render(request, 'UserScreen.html', context)

        context = {'data': 'Invalid login details'}
        return render(request, 'Login.html', context)
