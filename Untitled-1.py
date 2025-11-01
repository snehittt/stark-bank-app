import sys
import typing
from PyQt6.uic import loadUi
from PyQt6 import QtWidgets, QtCore, QtGui
from PyQt6.QtWidgets import QDialog, QApplication, QSplashScreen, QWidget, QMainWindow, QProgressBar
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QPixmap, QIcon
import mysql.connector as mys
import time
import datetime
import random




class WelcomeScreen(QDialog):
    def __init__(self):
        super(WelcomeScreen,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\welcomescreen.ui",self)
        self.login.clicked.connect(self.gotologin)
        self.create.clicked.connect(self.gotocreate)
        self.admin.clicked.connect(self.gotoadmin)
        qpixmap = QPixmap(r"C:\Users\91887\Documents\img\1.jpg")
        self.imglabel.setPixmap(qpixmap)
        self.setWindowTitle("Stark Bank")
        self.show()


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotocreate(self):
        create=CreateAccScreen()
        widget.addWidget(create)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoadmin(self):
        admin=AdminLogin()
        widget.addWidget(admin)
        widget.setCurrentIndex(widget.currentIndex()+1)



class AdminLogin(QDialog):
    def __init__(self):
        super(AdminLogin,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\admin.ui",self)
        self.adlogin.clicked.connect(self.adminfunction)
        self.ba1.clicked.connect(self.gotowelcomescreen)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-15 190749.png")
        self.label_4.setPixmap(qpixmap)


    def gotowelcomescreen(self):
        welcomescreen=WelcomeScreen()
        widget.addWidget(welcomescreen)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def adminfunction(self):
        aduser=self.adminuser.text()
        adpass=self.adminpass.text()
        adkey=self.key.text()

        if len(aduser)==0 or len(adpass)==0:
            self.error4.setText("PLease input all fields")

        else:
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            query='SELECT adpassword FROM admin WHERE adusername =\''+aduser+"\'"
            cur.execute(query)
            result_adpass=cur.fetchone()[0]
            query='SELECT adkey FROM admin WHERE adusername =\''+aduser+"\'"
            cur.execute(query)
            result_adkey=cur.fetchone()[0]

            if result_adpass!=adpass or result_adkey!=int(adkey):
                self.error4.setText('Invalid Username, Password or Key')

            else:
                AdminAction=AdminActions()
                widget.addWidget(AdminAction)
                widget.setCurrentIndex(widget.currentIndex()+1)



class AdminActions(QDialog):
    def __init__(self):
        super(AdminActions,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\Adminactions.ui",self)
        self.find.clicked.connect(self.finduserfunction)
        self.deleteuser.clicked.connect(self.deleteuserfunction)
        self.cradmin.clicked.connect(self.createadminfunction) 
        self.vr.clicked.connect(self.gotovr)
        self.vcr.clicked.connect(self.gotovcr)
        self.vcr_2.clicked.connect(self.gotovcr2)
        self.nr_2.clicked.connect(self.gotonr2)
        self.nr.clicked.connect(self.gotonr)
        self.blr.clicked.connect(self.gotoblr)
        self.ins.clicked.connect(self.gotoins)
        self.ba5.clicked.connect(self.gotoadminhome)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-15 191915.png")
        self.label_4.setPixmap(qpixmap)


    def gotoadminhome(self):
        admin=AdminLogin()
        widget.addWidget(admin)
        widget.setCurrentIndex(widget.currentIndex()+1)
  
    
    def gotoblr(self):
        mycon = mys.connect(host='localhost', user='root', password='7631', database='starkbankdb',
                            auth_plugin='mysql_native_password')
        cur = mycon.cursor()
        query = "SELECT * FROM bloan WHERE status = 'pending' "
        cur.execute(query)
        result=cur.fetchone()

        if result==None:
            ad2=AD2()
            widget.addWidget(ad2)
            widget.setCurrentIndex(widget.currentIndex()+1)

        else:
            bld=BLDetails()
            widget.addWidget(bld)
            widget.setCurrentIndex(widget.currentIndex()+1)
        


    def finduserfunction(self):
        finduser=FindUser()
        widget.addWidget(finduser)
        widget.setCurrentIndex(widget.currentIndex()+1)
    

    def gotoins(self):
        mycon = mys.connect(host='localhost', user='root', password='7631', database='starkbankdb',
                            auth_plugin='mysql_native_password')
        cur = mycon.cursor()
        query = "SELECT * FROM healthcare WHERE status = 'pending' "
        cur.execute(query)
        result=cur.fetchone()

        if result==None:
            ad2=AD2()
            widget.addWidget(ad2)
            widget.setCurrentIndex(widget.currentIndex()+1)

        else:
            ind=IDetails()
            widget.addWidget(ind)
            widget.setCurrentIndex(widget.currentIndex()+1)


    def gotovcr2(self):
        mycon = mys.connect(host='localhost', user='root', password='7631', database='starkbankdb',
                            auth_plugin='mysql_native_password')
        cur = mycon.cursor()
        query = "SELECT * FROM ploan WHERE status = 'pending' "
        cur.execute(query)
        result=cur.fetchone()

        if result==None:
            ad2=AD2()
            widget.addWidget(ad2)
            widget.setCurrentIndex(widget.currentIndex()+1)

        else:
            ld=LDetails()
            widget.addWidget(ld)
            widget.setCurrentIndex(widget.currentIndex()+1)
    
    
    def gotovcr(self):
        mycon = mys.connect(host='localhost', user='root', password='7631', database='starkbankdb',
                            auth_plugin='mysql_native_password')
        cur = mycon.cursor()
        query = "SELECT * FROM dbcard WHERE status = 'pending' "
        cur.execute(query)
        result=cur.fetchone()

        if result==None:
            ad2=AD2()
            widget.addWidget(ad2)
            widget.setCurrentIndex(widget.currentIndex()+1)

        else:
            cad=CAccountDetails()
            widget.addWidget(cad)
            widget.setCurrentIndex(widget.currentIndex()+1)

    
    def gotonr(self):
        mycon = mys.connect(host='localhost', user='root', password='7631', database='starkbankdb',
                            auth_plugin='mysql_native_password')
        cur = mycon.cursor()
        query = "SELECT * FROM nriloan WHERE status = 'pending' "
        cur.execute(query)
        result=cur.fetchone()

        if result==None:
            ad2=AD2()
            widget.addWidget(ad2)
            widget.setCurrentIndex(widget.currentIndex()+1)

        else:
            nld=NLDetails()
            widget.addWidget(nld)
            widget.setCurrentIndex(widget.currentIndex()+1)


    def gotovr(self):
        mycon = mys.connect(host='localhost', user='root', password='7631', database='starkbankdb',
                            auth_plugin='mysql_native_password')
        cur = mycon.cursor()
        query = "SELECT * FROM accinfo WHERE status = 'pending' "
        cur.execute(query)
        result=cur.fetchone()

        if result==None:
            ad2=AD2()
            widget.addWidget(ad2)
            widget.setCurrentIndex(widget.currentIndex()+1)

        else:
            ad=AccountDetails()
            widget.addWidget(ad)
            widget.setCurrentIndex(widget.currentIndex()+1)
    

    def gotonr2(self):
        mycon = mys.connect(host='localhost', user='root', password='7631', database='starkbankdb',
                            auth_plugin='mysql_native_password')
        cur = mycon.cursor()
        query = "SELECT * FROM nri WHERE status = 'pending'"
        cur.execute(query)
        result=cur.fetchone()

        if result==None:
            ad2=AD2()
            widget.addWidget(ad2)
            widget.setCurrentIndex(widget.currentIndex()+1)

        else:
            nd=NDetails()
            widget.addWidget(nd)
            widget.setCurrentIndex(widget.currentIndex()+1)


    def deleteuserfunction(self):
        deleteuser=DeleteUser()
        widget.addWidget(deleteuser)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def createadminfunction(self):
        admincreate=CreateAdminAccount()
        widget.addWidget(admincreate)
        widget.setCurrentIndex(widget.currentIndex()+1)



class NDetails(QDialog):
    def __init__(self):
        super(NDetails,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\nd.ui",self)
        self.ba1.clicked.connect(self.gotobank)
        self.deluse.clicked.connect(self.gotoaccountapp)
        self.deluse_2.clicked.connect(self.gotoar)
        stat='pending'
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM nri WHERE status = %s'
        params=(stat,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C_2.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(result[4])
        self.F.setText(str(result[5]))
        self.G.setText(str(result[6]))
        self.H.setText(str(result[7]))
        self.I.setText(result[8])
        self.J.setText(result[9])
        

    def gotoaccountapp(self):
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query="UPDATE nri set status='approved' WHERE status= 'pending'"
        cur.execute(query)
        mycon.commit()

        aa1=AAp1()
        widget.addWidget(aa1)
        widget.setCurrentIndex(widget.currentIndex()+1)
    

    def gotoar(self):
        ar1=AR1()
        widget.addWidget(ar1)
        widget.setCurrentIndex(widget.currentIndex()+1)
  

    def gotobank(self):
        BankAcc=AccountCreate()
        widget.addWidget(BankAcc)
        widget.setCurrentIndex(widget.currentIndex()+1)



class LDetails(QDialog):
    def __init__(self):
        super(LDetails,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\pd1.ui",self)
        self.ba1.clicked.connect(self.adminac)
        self.deluse.clicked.connect(self.gotoaccountapp)
        self.deluse_2.clicked.connect(self.gotoar)
        stat='pending'
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM ploan WHERE status = %s'
        params=(stat,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C_2.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(result[4])
        self.F.setText(str(result[6]))
        self.G.setText(str(result[7]))
        self.H.setText(str(result[10]))
        self.I.setText(str(result[9]))
        self.J.setText(str(result[11]))
        self.J_2.setText(str(result[12]))
        
        

    def gotoaccountapp(self):
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query="UPDATE ploan set status='approved' WHERE status= 'pending'"
        cur.execute(query)
        mycon.commit()

        aa1=AAp1()
        widget.addWidget(aa1)
        widget.setCurrentIndex(widget.currentIndex()+1)
    

    def gotoar(self):
        ar1=AR1()
        widget.addWidget(ar1)
        widget.setCurrentIndex(widget.currentIndex()+1)
  

    def adminac(self):
        AdminAction=AdminActions()
        widget.addWidget(AdminAction)
        widget.setCurrentIndex(widget.currentIndex()+1)



class IDetails(QDialog):
    def __init__(self):
        super(IDetails,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\id.ui",self)
        self.ba1.clicked.connect(self.adminac)
        self.deluse.clicked.connect(self.gotoaccountapp)
        self.deluse_2.clicked.connect(self.gotoar)
        stat='pending'  
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM healthcare WHERE status = %s'
        params=(stat,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(str(result[4]))
        self.F.setText(str(result[5]))
        self.G.setText(result[6])
        self.H.setText(str(result[7]))
        

    def gotoaccountapp(self):
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query="UPDATE healthcare set status='approved' WHERE status= 'pending'"
        cur.execute(query)
        mycon.commit()

        aa1=AAp1()
        widget.addWidget(aa1)
        widget.setCurrentIndex(widget.currentIndex()+1)
    

    def gotoar(self):
        ar1=AR1()
        widget.addWidget(ar1)
        widget.setCurrentIndex(widget.currentIndex()+1)
  

    def adminac(self):
        AdminAction=AdminActions()
        widget.addWidget(AdminAction)
        widget.setCurrentIndex(widget.currentIndex()+1)


class BLDetails(QDialog):
    def __init__(self):
        super(BLDetails,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\ld.ui",self)
        self.ba1.clicked.connect(self.adminac)
        self.deluse.clicked.connect(self.gotoaccountapp)
        self.deluse_2.clicked.connect(self.gotoar)
        stat='pending'
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM bloan WHERE status = %s'
        params=(stat,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(str(result[4]))
        self.F.setText(str(result[5]))
        self.G.setText(str(result[8]))
        self.H.setText(str(result[9]))
        self.I.setText(str(result[6]))
        self.J.setText(str(result[7]))
        

    def gotoaccountapp(self):
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query="UPDATE bloan set status='approved' WHERE status= 'pending'"
        cur.execute(query)
        mycon.commit()

        aa1=AAp1()
        widget.addWidget(aa1)
        widget.setCurrentIndex(widget.currentIndex()+1)
    

    def gotoar(self):
        ar1=AR1()
        widget.addWidget(ar1)
        widget.setCurrentIndex(widget.currentIndex()+1)
  

    def adminac(self):
        AdminAction=AdminActions()
        widget.addWidget(AdminAction)
        widget.setCurrentIndex(widget.currentIndex()+1)



class NLDetails(QDialog):
    def __init__(self):
        super(NLDetails,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\pd1.ui",self)
        self.ba1.clicked.connect(self.adminac)
        self.deluse.clicked.connect(self.gotoaccountapp)
        self.deluse_2.clicked.connect(self.gotoar)
        stat='pending'
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM nriloan WHERE status = %s'
        params=(stat,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C_2.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(result[4])
        self.F.setText(str(result[6]))
        self.G.setText(str(result[7]))
        self.H.setText(str(result[10]))
        self.I.setText(str(result[9]))
        self.J.setText(str(result[11]))
        self.J_2.setText(str(result[12]))
        

    def gotoaccountapp(self):
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query="UPDATE nriloan set status='approved' WHERE status= 'pending'"
        cur.execute(query)
        mycon.commit()

        aa1=AAp1()
        widget.addWidget(aa1)
        widget.setCurrentIndex(widget.currentIndex()+1)
    

    def gotoar(self):
        ar1=AR1()
        widget.addWidget(ar1)
        widget.setCurrentIndex(widget.currentIndex()+1)
  

    def adminac(self):
        AdminAction=AdminActions()
        widget.addWidget(AdminAction)
        widget.setCurrentIndex(widget.currentIndex()+1)



class BLR(QDialog):
    def __init__(self):
        super(BLR,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\ld.ui",self)
        self.ba1.clicked.connect(self.adminac)
        self.deluse.clicked.connect(self.gotoaccountapp)
        self.deluse_2.clicked.connect(self.gotoar)
        stat='pending'
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query="SELECT * FROM bloan WHERE status = 'pending'"
        cur.execute(query)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(str(result[4]))
        self.F.setText(str(result[5]))
        self.G.setText(str(result[8]))
        self.H.setText(str(result[9]))
        self.I.setText(str(result[6]))
        self.J.setText(str(result[7]))
        

    def gotoaccountapp(self):
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query="UPDATE bloan set status='approved' WHERE status= 'pending'"
        cur.execute(query)
        mycon.commit()

        aa1=AAp1()
        widget.addWidget(aa1)
        widget.setCurrentIndex(widget.currentIndex()+1)
    

    def gotoar(self):
        ar1=AR1()
        widget.addWidget(ar1)
        widget.setCurrentIndex(widget.currentIndex()+1)
  

    def adminac(self):
        AdminAction=AdminActions()
        widget.addWidget(AdminAction)
        widget.setCurrentIndex(widget.currentIndex()+1)
        widget.setCurrentIndex(widget.currentIndex()+1)



class CAccountDetails(QDialog):
    def __init__(self):
        super(CAccountDetails,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\cd.ui",self)
        self.ba1.clicked.connect(self.adminac)
        self.deluse.clicked.connect(self.gotoaccountapp)
        self.deluse_2.clicked.connect(self.gotoar)
        stat='pending'
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM dbcard WHERE status = %s'
        params=(stat,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(result[2])
        self.F.setText(str(result[5]))
        self.G.setText(str(result[7]))
        self.H.setText(str(result[6]))
        

    def gotoaccountapp(self):
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query="UPDATE dbcard set status='approved' WHERE status= 'pending'"
        cur.execute(query)
        mycon.commit()

        aa1=AAp1()
        widget.addWidget(aa1)
        widget.setCurrentIndex(widget.currentIndex()+1)
    

    def gotoar(self):
        ar1=AR1()
        widget.addWidget(ar1)
        widget.setCurrentIndex(widget.currentIndex()+1)
  

    def adminac(self):
        AdminAction=AdminActions()
        widget.addWidget(AdminAction)
        widget.setCurrentIndex(widget.currentIndex()+1)



class AAp1(QDialog):
    def __init__(self):
        super(AAp1,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\aap.ui",self)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-17 201208.png")
        self.label_2.setPixmap(qpixmap)
        self.deluse_2.clicked.connect(self.gotoadminactions)
    

    def gotoadminactions(self):
        AdminAction=AdminActions()
        widget.addWidget(AdminAction)
        widget.setCurrentIndex(widget.currentIndex()+1)



class AR1(QDialog):
    def __init__(self):
        super(AR1,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\ar.ui",self)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-17 202432.png")
        self.label_2.setPixmap(qpixmap)
        self.deluse_2.clicked.connect(self.gotoadminactions)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        stta='pending'
        query="DELETE FROM accinfo WHERE status = %s"
        params=(stta,)
        cur.execute(query,params)
        mycon.commit


    def gotoadminactions(self):
        AdminAction=AdminActions()
        widget.addWidget(AdminAction)
        widget.setCurrentIndex(widget.currentIndex()+1)




class CreateAdminAccount(QDialog):
    def __init__(self):
        super(CreateAdminAccount,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\admincreate.ui",self)
        self.adminsign.clicked.connect(self.gotocreateadmin)
        self.ba7.clicked.connect(self.gotoadminac)


    def gotoadminac(self):
        AdminAction=AdminActions()
        widget.addWidget(AdminAction)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotocreateadmin(self):
        AdminUser=self.aus.text()
        AdminPass=self.apas.text()
        AdminKey=self.ake.text()

        if len(AdminUser)==0 or len(AdminPass)==0 or len(AdminKey)==0:
            self.error2.setText("Please enter all inputs")

        else:
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            admininfo=[AdminUser,AdminPass,AdminKey]
            query="INSERT INTO admin VALUES ('{0}','{1}',{2})".format(AdminUser,AdminPass,AdminKey)
            cur.execute(query)
            mycon.commit()
            AdminAction=AdminActions()
            widget.addWidget(AdminAction)
            widget.setCurrentIndex(widget.currentIndex()+1)  



class FindUser(QDialog):
    def __init__(self):
        super(FindUser, self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\userfind.ui", self)
        self.findus.clicked.connect(self.finding)
        self.b10.clicked.connect(self.adminac)


    def adminac(self):
        AdminAction = AdminActions()
        widget.addWidget(AdminAction)
        widget.setCurrentIndex(widget.currentIndex() + 1)


    def finding(self):
        DupliFno = self.ano1.text()
        FdPIN = int(self.apass1.text())

        if len(DupliFno) == 0 or FdPIN == 0:
            self.error_2.setText("Please fill all the fields!")
            return  
        mycon = mys.connect(host='localhost', user='root', password='7631', database='starkbankdb',
                            auth_plugin='mysql_native_password')
        cur = mycon.cursor()
        query = 'SELECT PIN FROM accounts WHERE AccountNumber=%s'
        params = (DupliFno,)
        cur.execute(query, params)

        try:
            result = cur.fetchone()[0]
        except TypeError:
            self.error_2.setText("User does not exist")
            return
        finally:
            mycon.close()
        if result != FdPIN:
            self.error_2.setText("User does not exist")
        else:
            userdetails = Userdetails(DupliFno)
            widget.addWidget(userdetails)
            widget.setCurrentIndex(widget.currentIndex() + 1)



class Userdetails(QDialog):
    def __init__(self, DupliFno):
        super(Userdetails, self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\userdetails.ui", self)
        self.ba1.clicked.connect(self.adminac)
        mycon = mys.connect(host='localhost', user='root', password='7631', database='starkbankdb',
                            auth_plugin='mysql_native_password')
        cur = mycon.cursor()
        query = 'SELECT * FROM accinfo WHERE accountno = %s'
        params = (DupliFno,)
        cur.execute(query, params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.D.setText(result[2])
        self.E.setText(result[3])
        self.E_2.setText(result[4])
        self.E_3.setText(str(result[5]))
        self.E_4.setText(str(result[6]))
        self.E_5.setText(str(result[7]))


    def adminac(self):
        AdminAction = AdminActions()
        widget.addWidget(AdminAction)
        widget.setCurrentIndex(widget.currentIndex() + 1)  



class DeleteUser(QDialog):
    def __init__(self):
        super(DeleteUser,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\deleteuser.ui",self)
        self.delluser.clicked.connect(self.deleting)   
        self.ba6.clicked.connect(self.adminac) 


    def adminac(self):
        AdminAction=AdminActions()
        widget.addWidget(AdminAction)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def deleting(self):
        DN=self.delname.text()
        DNO=self.delno.text()
        DPIN=self.delpin.text()
        
        if len(DN)==0 or len(DNO)==0 or len(DPIN)==0:
            self.error8.setText("Please enter all fields")

        else:
            self.error8_2.setText("Successfully Deleted!")
            
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query1='DELETE FROM accinfo WHERE accountno=\''+DNO+"\'"
        query2='DELETE FROM accounts WHERE accountnumber=\''+DNO+"\'"
        cur.execute(query1)
        mycon.commit()
        cur.execute(query2)
        mycon.commit()
        mycon.close()



class LoginScreen(QDialog):
    def __init__(self):
        super(LoginScreen, self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\login.ui",self)
        self.password.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
        self.login.clicked.connect(self.loginfunction)
        self.ba1.clicked.connect(self.gotowelcomescreen)
        qpixmap1 = QPixmap(r"C:\Users\91887\Documents\img\4630620.png")
        self.imglabel.setPixmap(qpixmap1)


    def loginfunction(self):
        user=self.username.text()
        password=self.password.text()
        us=user
        pas=password

        if len(user)==0 or len(password)==0:
            self.error_2.setText("PLease input all fields")

        else:
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            query='SELECT password FROM essdetails WHERE username =\''+user+"\'"
            cur.execute(query)
            result_pass=cur.fetchone()[0]

            if result_pass!=pas:
                self.error_2.setText("Invalid username or password") 

            else:
                query='SELECT status FROM accinfo WHERE username =\''+user+"\'"
                cur.execute(query)
                result_pass=cur.fetchone()[0]
                if result_pass!='pending':
                    ad1=AD1(pas)
                    widget.addWidget(ad1)
                    widget.setCurrentIndex(widget.currentIndex()+1)

                else:
                    rs=ReqSub()
                    widget.addWidget(rs)
                    widget.setCurrentIndex(widget.currentIndex()+1)


    def gotowelcomescreen(self):
        welcomescreen=WelcomeScreen()
        widget.addWidget(welcomescreen)
        widget.setCurrentIndex(widget.currentIndex()+1)



class AD1(QDialog):
    def __init__(self,pas):
        super(AD1,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\ad1.ui",self)
        self.deluse.clicked.connect(self.gotobmain)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM accinfo WHERE pwd = %s'
        params=(pas,)
        cur.execute(query,params)
        result=cur.fetchone()
        if result!=None:
            self.A.setText(result[0])
            self.B.setText(result[1])
            self.C.setText(result[2])
            self.D.setText(result[3])
            self.E.setText(result[4])
            self.F.setText(str(result[5]))
            self.G.setText(str(result[6]))
            self.H.setText(str(result[7]))


    def gotobmain(self):
        bmain=BankMainPage()
        widget.addWidget(bmain)
        widget.setCurrentIndex(widget.currentIndex()+1)

        

class AccountCreate(QDialog):
    def __init__(self):
        super(AccountCreate,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\BAccCreation.ui",self)
        self.accountcreate.clicked.connect(self.createbankacfunction)
        self.samt.setMinimum(5000)
        self.samt.setMaximum(10000000000)
        self.ba9.clicked.connect(self.gotocreate)


    def gotocreate(self):
        create=CreateAccScreen()
        widget.addWidget(create)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def createbankacfunction(self):
        AName=self.accname.text()
        AName2=self.accname2.text()
        Atype=self.comboBox.currentText()
        ANumber=random.randint(10**11, (10**12)-1)
        PANnumber=self.pan.text()
        Nominee=self.nom.text()
        StartingAmount=self.samt.value()
        PIN=random.randint(10**3, (10**4)-1)
        city=self.city.text()
        zip=self.zip.text()
        stat='pending'
        user=self.user.text()
        pwd=self.pa.text()
        
        if len(AName)==0 or len(Atype)==0 or len(PANnumber)==0 or len(Nominee)==0 or StartingAmount==0 or len(city)==0 or len(zip)==0:
            self.error2_2.setText("Please enter all inputs")

        else:
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            accountess=[ANumber,PIN]
            query="INSERT INTO accounts VALUES ('{0}','{1}')".format(ANumber,PIN)
            cur.execute(query)
            mycon.commit()
            
            Accountinfo=[AName,AName2,Nominee,Atype,PANnumber,StartingAmount,ANumber,PIN,city,zip,user,pwd]
            query="INSERT INTO accinfo VALUES('{0}','{1}','{2}','{3}','{4}',{5},'{6}','{7}','{8}','{9}','{10}','{11}','{12}')".format(AName,AName2,Nominee,Atype,PANnumber,StartingAmount,ANumber,PIN,city,zip,stat,user,pwd)
            cur.execute(query)
            mycon.commit()
            mycon.close

            rs=ReqSub()
            widget.addWidget(rs)
            widget.setCurrentIndex(widget.currentIndex()+1)



class ReqSub(QDialog):
    def __init__(self):
        super(ReqSub,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\rs.ui",self)
        self.deluse.clicked.connect(self.gotowelcomescreen)
        qpixmap1 = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-17 192235.png")
        self.label_2.setPixmap(qpixmap1)


    def gotowelcomescreen(self):
        ws=WelcomeScreen()
        widget.addWidget(ws)
        widget.setCurrentIndex(widget.currentIndex()+1)



class AccountDetails(QDialog):
    def __init__(self):
        super(AccountDetails,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\ad.ui",self)
        self.ba1.clicked.connect(self.adminac)
        self.deluse.clicked.connect(self.gotoaccountapp)
        self.deluse_2.clicked.connect(self.gotoar)
        stat='pending'
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM accinfo WHERE status = %s'
        params=(stat,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(result[4])
        self.F.setText(str(result[5]))
        self.G.setText(result[8])
        self.H.setText(result[9])
        

    def gotoaccountapp(self):
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query="UPDATE accinfo set status='approved' WHERE status= 'pending'"
        cur.execute(query)
        mycon.commit()

        aa=AAp()
        widget.addWidget(aa)
        widget.setCurrentIndex(widget.currentIndex()+1)
    

    def adminac(self):
        AdminAction=AdminActions()
        widget.addWidget(AdminAction)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoar(self):
        ar=AR()
        widget.addWidget(ar)
        widget.setCurrentIndex(widget.currentIndex()+1)
  

    def gotobank(self):
        BankAcc=AccountCreate()
        widget.addWidget(BankAcc)
        widget.setCurrentIndex(widget.currentIndex()+1)



class AD2(QDialog):
    def __init__(self):
        super(AD2,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\ad2.ui",self)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-19 200844.png")
        self.label_2.setPixmap(qpixmap)
        self.deluse.clicked.connect(self.gotoadminactions)


    def gotoadminactions(self):
        AdminAction = AdminActions()
        widget.addWidget(AdminAction)
        widget.setCurrentIndex(widget.currentIndex() + 1)  



class AAp(QDialog):
    def __init__(self):
        super(AAp,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\aap.ui",self)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-17 201208.png")
        self.label_2.setPixmap(qpixmap)
        self.deluse_2.clicked.connect(self.gotoadminactions)
    

    def gotoadminactions(self):
        AdminAction=AdminActions()
        widget.addWidget(AdminAction)
        widget.setCurrentIndex(widget.currentIndex()+1)



class AR(QDialog):
    def __init__(self):
        super(AR,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\ar.ui",self)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-17 202432.png")
        self.label_2.setPixmap(qpixmap)
        self.deluse_2.clicked.connect(self.gotoadminactions)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        stta='pending'
        query="DELETE FROM accinfo WHERE status = %s"
        params=(stta,)
        cur.execute(query,params)
        mycon.commit


    def gotoadminactions(self):
        AdminAction=AdminActions()
        widget.addWidget(AdminAction)
        widget.setCurrentIndex(widget.currentIndex()+1)



class NAccountDetails(QDialog):
    def __init__(self):
        super(NAccountDetails,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\ad.ui",self)
        self.ba1.clicked.connect(self.adminac)
        self.deluse.clicked.connect(self.gotoaccountapp)
        self.deluse_2.clicked.connect(self.gotoar)
        stat='pending'
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM accinfo WHERE status = %s'
        params=(stat,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(result[4])
        self.F.setText(str(result[5]))
        self.G.setText(result[8])
        self.H.setText(result[9])
        

    def gotoaccountapp(self):
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query="UPDATE accinfo set status='approved' WHERE status= 'pending'"
        cur.execute(query)
        mycon.commit()

        aa=AAp()
        widget.addWidget(aa)
        widget.setCurrentIndex(widget.currentIndex()+1)
    

    def adminac(self):
        AdminAction=AdminActions()
        widget.addWidget(AdminAction)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoar(self):
        ar=AR()
        widget.addWidget(ar)
        widget.setCurrentIndex(widget.currentIndex()+1)
  

    def gotobank(self):
        BankAcc=AccountCreate()
        widget.addWidget(BankAcc)
        widget.setCurrentIndex(widget.currentIndex()+1)



class AccountLogin(QDialog):
    def __init__(self):
        super(AccountLogin,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\BAcclogin.ui",self)
        self.apass.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
        self.logbcac.clicked.connect(self.accountloginfunction)
        self.ba3.clicked.connect(self.bankacc)
    
    def bankacc(self):
        BankAcc= BankAccount()
        widget.addWidget(BankAcc)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def accountloginfunction(self):
        AccNo=self.ano.text()
        APassword=self.apass.text()

        if len(AccNo)==0 or len(APassword)==0:
            self.error5.setText("Please fill in all inputs")

        else:
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            query='SELECT PIN FROM accounts WHERE accountnumber =\''+AccNo+"\'"
            cur.execute(query)
            result_PIN=cur.fetchone()[0]
            
            if result_PIN!=APassword:
                self.error5.setText("Invalid accountnumber or PIN")

            else:
                bmain=BankMainPage()
                widget.addWidget(bmain)
                widget.setCurrentIndex(widget.currentIndex()+1)



class BankMainPage(QDialog):
    def __init__(self):
        super(BankMainPage,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\BankMain.ui",self)
        self.personal.clicked.connect(self.gotopersonal)
        self.nri.clicked.connect(self.gotonri)
        self.buzz.clicked.connect(self.gotobuzz)
        self.inter.clicked.connect(self.gotointernational)
        self.agri.clicked.connect(self.gotoagripage)
        self.about.clicked.connect(self.gotoaboutus)
        self.logout.clicked.connect(self.gotologin)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 142150.png")
        self.label.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)
        
  
    def gotopersonal(self):
        personal=PersonalPage()
        widget.addWidget(personal)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotointernational(self):
        inter=InternationalPage()
        widget.addWidget(inter)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1) 


    def gotoaboutus(self):
        aboutus=AboutUsPage()
        widget.addWidget(aboutus)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)



class AboutUsPage(QDialog):
    def __init__(self):
        super(AboutUsPage,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\aboutus.ui",self)
        self.ba17.clicked.connect(self.gotobankmain)
        self.personal.clicked.connect(self.gotopersonal)
        self.nri.clicked.connect(self.gotonri)
        self.buzz.clicked.connect(self.gotobuzz)
        self.agri.clicked.connect(self.gotoagripage)
        self.logout.clicked.connect(self.gotologin)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)
        
    
    def gotobankmain(self):
        bmain=BankMainPage()
        widget.addWidget(bmain)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotopersonal(self):
        personal=PersonalPage()
        widget.addWidget(personal)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotointernational(self):
        inter=InternationalPage()
        widget.addWidget(inter)
        widget.setCurrentIndex(widget.currentIndex()+1)  


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1) 


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)



class AgriPage(QDialog):
    def __init__(self):
        super(AgriPage,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\Agri.ui",self)
        self.ba16.clicked.connect(self.gotobankmain)
        self.personal.clicked.connect(self.gotopersonal)
        self.nri.clicked.connect(self.gotonri)
        self.buzz.clicked.connect(self.gotobuzz)
        self.about.clicked.connect(self.gotoaboutus)
        self.logout.clicked.connect(self.gotologin)
        self.al.clicked.connect(self.gotoagriloan)
        self.kc.clicked.connect(self.gotokcredit)
        self.ml.clicked.connect(self.gotomngl)
        self.mc.clicked.connect(self.gotomgc)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 105743.png")
        self.label_2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 110148.png")
        self.label_3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 110710.png")
        self.label_5.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 111243.png")
        self.label_6.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)
        
     
    def gotobankmain(self):
        bmain=BankMainPage()
        widget.addWidget(bmain)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotopersonal(self):
        personal=PersonalPage()
        widget.addWidget(personal)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotointernational(self):
        inter=InternationalPage()
        widget.addWidget(inter)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoaboutus(self):
        aboutus=AboutUsPage()
        widget.addWidget(aboutus)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagriloan(self):
        agriloan=ALoan()
        widget.addWidget(agriloan)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotokcredit(self):
        gotokc=KissanCredit()
        widget.addWidget(gotokc)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotomngl(self):
        mngl=Mngl()
        widget.addWidget(mngl)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotomgc(self):
        mgc=MGC()
        widget.addWidget(mgc)
        widget.setCurrentIndex(widget.currentIndex()+1)



class MGC(QDialog):
    def __init__(self):
        super(MGC,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\enterkc.ui",self)
        self.ba12.clicked.connect(self.gotoagripage)
        self.openac.clicked.connect(self.kcd)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 095850.png")
        self.l8.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101831.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1) 


    def kcd(self):
        Cno=self.lid.text()
        CVV=self.lkey.text()

        if len(Cno)==0 or len(CVV)==0:
            self.errorA.setText("Please enter all the fields!")

        else:
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            enter=[Cno,CVV]
            query='SELECT CVV from  WHERE kcredit CardNo = %s'
            params=(Cno,)
            cur.execute(query,params)
            result=cur.fetchone()[0]
            mycon.close()

            if str(result)!=CVV:
                self.errorA.setText("Invalid LoanID or Key!")
                
            else:
                kca=Kca(Cno)
                widget.addWidget(kca)
                widget.setCurrentIndex(widget.currentIndex()+1) 



class Kca(QDialog):
    def __init__(self,Cno):
        super(Kca,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\kcd.ui",self)
        self.deluse.clicked.connect(lambda: self.gotodeluse(self.Cno))
        self.gb.clicked.connect(self.gotoagripage)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM kcredit WHERE CardNo = %s'
        params=(Cno,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(result[4])
        self.F.setText(str(result[5]))
        self.G.setText(result[6])
        self.H.setText(result[7])
        self.I.setText(str(result[8]))
        self.J.setText(str(result[9]))
        self.Cno = Cno


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1) 


    def gotodeluse(self,Cno):
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='DELETE FROM kcredit WHERE CardNo = %s'
        params=(Cno,)
        cur.execute(query,params)
        mycon.commit()
        mycon.close()
       
        kdelaT=KDeletedT()
        widget.addWidget(kdelaT)
        widget.setCurrentIndex(widget.currentIndex()+1)



class KDeletedT(QDialog):
    def __init__(self):
        super(KDeletedT,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\delakc.ui",self)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.gb.clicked.connect(self.gotoagripage)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 095850.png")
        self.l8.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101831.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)
        

    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1) 


class Mngl(QDialog):
    def __init__(self):
        super(Mngl,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\enteral.ui",self)
        self.ba12.clicked.connect(self.gotoagripage)
        self.openac.clicked.connect(self.ald)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 095850.png")
        self.l8.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101831.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)
        
   
    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1) 


    def ald(self):
        lid=self.lid.text()
        LK=self.lkey.text()

        if len(lid)==0 or len(LK)==0:
            self.errorA.setText("Please enter all the fields!")

        else:
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            enter=[lid,LK]
            query='SELECT lkey from aloan WHERE lid = %s'
            params=(lid,)
            cur.execute(query,params)
            result=cur.fetchone()[0]
            mycon.close()

            if str(result)!=LK:
                self.errorA.setText("Invalid LoanID or Key!")

            else:
                approvedal=ALApproved(lid)
                widget.addWidget(approvedal)
                widget.setCurrentIndex(widget.currentIndex()+1)



class KissanCredit(QDialog):
    def __init__(self):
        super(KissanCredit,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\KC.ui",self)
        self.tim.setMinimum(1)
        self.tim_2.setMinimum(50000)
        self.tim_2.setMaximum(1000000000)
        self.ba25.clicked.connect(self.gotoagripage)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.ba25.clicked.connect(self.gotoagripage)
        self.logout.clicked.connect(self.gotologin)
        self.req.clicked.connect(self.creditissue)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 095850.png")
        self.l8.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101831.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1)  


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def creditissue(self):
        FN=self.fir.text()
        LN=self.las.text()
        PN=self.Pno.text()
        VAL=self.tim.value()
        City=self.zip.text()
        lim=self.tim_2.value()
        type=self.typ.currentText()
        CVV=random.randint(100, 999)
        Cno=random.randint(10000, 99999)
        ZIP=self.ckd.text()

        if len(FN)==0 or len(LN)==0 or len(PN)==0 or VAL==0 or len(City)==0 or lim==0 or len(ZIP)==0:
            self.errorD.setText("Please fill all the fields!")
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        kcredit=[FN,LN,PN,VAL,City,lim,ZIP,type,Cno,CVV]
        query="INSERT INTO kcredit VALUES ('{0}','{1}','{2}',{3},'{4}',{5},'{6}','{7}',{8},{9})".format(FN,LN,PN,VAL,City,lim,ZIP,type,Cno,CVV)
        cur.execute(query)
        mycon.commit()
        mycon.close()
        approvedkc=KCApproved(Cno)
        widget.addWidget(approvedkc)
        widget.setCurrentIndex(widget.currentIndex()+1)  



class KCApproved(QDialog):
    def __init__(self,Cno):
        super(KCApproved,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\approvedkc.ui",self)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.gb.clicked.connect(self.gotoagripage)
        self.logout.clicked.connect(self.gotologin)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM kcredit WHERE CardNo = %s'
        params=(Cno,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(result[4])
        self.F.setText(str(result[5]))
        self.G.setText(result[6])
        self.H.setText(result[7])
        self.I.setText(str(result[8]))
        self.J.setText(str(result[9]))


    def gotosetm1(self):
        self.errorC.setText("Cannot switch menu now!")


    def gotocards(self):
        card=CardPage()
        widget.addWidget(card)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1) 



class ALoan(QDialog):
    def __init__(self):
        super(ALoan,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\agrirates.ui",self)
        self.ba22.clicked.connect(self.gotoagriloan)
        self.personal.clicked.connect(self.gotopersonal)
        self.nri.clicked.connect(self.gotonri)
        self.buzz.clicked.connect(self.gotobuzz)
        self.agri.clicked.connect(self.gotoagripage)
        self.about.clicked.connect(self.gotoaboutus)
        self.logout.clicked.connect(self.gotologin)
        self.cont.clicked.connect(self.seekaloan)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 095850.png")
        self.l8.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101831.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)
  

    def gotoagriloan(self):
        agriloan=ALoan()
        widget.addWidget(agriloan)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotopersonal(self):
        personal=PersonalPage()
        widget.addWidget(personal)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1)  


    def gotoaboutus(self):
        aboutus=AboutUsPage()
        widget.addWidget(aboutus)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def seekaloan(self):
        seekaloan=SALoan()
        widget.addWidget(seekaloan)
        widget.setCurrentIndex(widget.currentIndex()+1)



class SALoan(QDialog):
    def __init__(self):
        super(SALoan,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\croploan.ui",self)
        self.tim.setMinimum(1)
        self.tim_2.setMinimum(50000)
        self.tim_2.setMaximum(1000000000)
        self.ba32.clicked.connect(self.seekaloan)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.ba32.clicked.connect(self.gotobloans)
        self.logout.clicked.connect(self.gotologin)
        self.seekbl.clicked.connect(self.gotoseekbl)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 095850.png")
        self.l8.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101831.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def seekaloan(self):
        seekaloan=SALoan()
        widget.addWidget(seekaloan)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobloans(self):
        bloans=BLoanPage()
        widget.addWidget(bloans)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoseekbl(self):
        FN=self.fir.text()
        LN=self.las.text()
        LT=self.typ.currentText()
        PNo=self.Pno.text()
        val=self.tim.value()
        amo=self.tim_2.value()
        Ano=self.lid.text()
        APIN=self.lkey.text()
        lid=random.randint(10*7,(10*8)-1)
        lpass=random.randint(1000,9999)

        if len(FN)==0 or len(LN)==0 or len(LT)==0 or len(PNo)==0 or val==0 or amo==0 or len(Ano)==0 or len(APIN)==0:
            self.errorA.setText("Please fill all the fields!")
        
        if LT=='Crop Loan':
            interest=3
            dueAmount=(amo*3*val)/100

        if LT=='Tractor Loan':
            interest=4
            dueAmount=(amo*4*val)/100

        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        bloan=[FN,LN,LT,PNo,val,amo,Ano,APIN,interest,dueAmount,lid,lpass]
        query="INSERT INTO aloan VALUES ('{0}','{1}','{2}','{3}',{4},{5},{6},{7},{8},{9},'{10}','{11}')".format(FN,LN,LT,PNo,val,amo,lid,lpass,interest,dueAmount,Ano,APIN)
        cur.execute(query)
        mycon.commit()
        query = 'UPDATE accinfo SET balance = balance + %s WHERE accountno = %s'
        params = (amo, Ano)
        cur.execute(query, params)
        mycon.commit()
        mycon.close()
        approvedal=ALApproved(lid)
        widget.addWidget(approvedal)
        widget.setCurrentIndex(widget.currentIndex()+1)



class ALApproved(QDialog):
    def __init__(self,lid):
        super(ALApproved,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\approvedal.ui",self)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.gb.clicked.connect(self.gotoagriloan)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM aloan WHERE lid = %s'
        params=(lid,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(result[2])
        self.D.setText(str(result[3]))
        self.E.setText(result[4])
        self.F.setText(str(result[5]))
        self.G.setText(str(result[8]))
        self.H.setText(str(result[9]))
        self.I.setText(result[6])
        self.J.setText(result[7])


    def gotosetm1(self):
        self.errorA.setText("Cannot switch options now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotohcare(self):
        hcare=HCare()
        widget.addWidget(hcare)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobloans(self):
        bloans=BLoanPage()
        widget.addWidget(bloans)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagriloan(self):
        agriloan=ALoan()
        widget.addWidget(agriloan)
        widget.setCurrentIndex(widget.currentIndex()+1)



class BusinessPage(QDialog):
    def __init__(self):
        super(BusinessPage,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\buzz.ui",self)
        self.ba14.clicked.connect(self.gotobankmain)
        self.personal.clicked.connect(self.gotopersonal)
        self.nri.clicked.connect(self.gotonri)
        self.agri.clicked.connect(self.gotoagripage)
        self.about.clicked.connect(self.gotoaboutus)
        self.logout.clicked.connect(self.gotologin)
        self.hcare.clicked.connect(self.gotohcare)
        self.bloans.clicked.connect(self.gotobloans)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 104720.png")
        self.label_2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 104948.png")
        self.label_3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotobankmain(self):
        bmain=BankMainPage()
        widget.addWidget(bmain)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotopersonal(self):
        personal=PersonalPage()
        widget.addWidget(personal)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotointernational(self):
        inter=InternationalPage()
        widget.addWidget(inter)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1)  


    def gotoaboutus(self):
        aboutus=AboutUsPage()
        widget.addWidget(aboutus)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotohcare(self):
        hcare=HCare()
        widget.addWidget(hcare)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobloans(self):
        bloanspage=BLoanPage()
        widget.addWidget(bloanspage)
        widget.setCurrentIndex(widget.currentIndex()+1)



class BLoanPage(QDialog):
    def __init__(self):
        super(BLoanPage,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\bloans.ui",self)
        self.ba31.clicked.connect(self.gotobuzz)
        self.personal.clicked.connect(self.gotopersonal)
        self.nri.clicked.connect(self.gotonri)
        self.buzz.clicked.connect(self.gotobuzz)
        self.agri.clicked.connect(self.gotoagripage)
        self.about.clicked.connect(self.gotoaboutus)
        self.logout.clicked.connect(self.gotologin)
        self.seekl.clicked.connect(self.seekbloan)
        self.loans.clicked.connect(self.vbl)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 135841.png")
        self.label_2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 140143.png")
        self.label_3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotopersonal(self):
        personal=PersonalPage()
        widget.addWidget(personal)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotointernational(self):
        inter=InternationalPage()
        widget.addWidget(inter)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1)  


    def gotoaboutus(self):
        aboutus=AboutUsPage()
        widget.addWidget(aboutus)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def seekbloan(self):
        seekbl=SeekBL()
        widget.addWidget(seekbl)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def vbl(self):
        vbl=VBL()
        widget.addWidget(vbl)
        widget.setCurrentIndex(widget.currentIndex()+1)



class VBL(QDialog):
    def __init__(self):
        super(VBL,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\enterbhc.ui",self)
        self.ba12.clicked.connect(self.gotohcare)
        self.openac.clicked.connect(self.hcd)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotohcare(self):
        hcare=HCare()
        widget.addWidget(hcare)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def hcd(self):
        LID=self.lid.text()
        LK=self.lkey.text()

        if len(LID)==0 or len(LK)==0:
            self.errorA.setText("Please enter all the fields!")

        else:
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            enter=[LID,LK]
            query='SELECT LoanKey,status from bloan WHERE LoanID=%s'
            params=(LID,)
            cur.execute(query,params)
            result=cur.fetchone()
            mycon.close()

            if str(result[0])!=LK:
                self.errorA.setText("Invalid LoanID or Key!")
            
            elif result[1]=='pending':
                rs=ReqSub()
                widget.addWidget(rs)
                widget.setCurrentIndex(widget.currentIndex()+1) 


            else:
                mbl=MBL(LID)
                widget.addWidget(mbl)
                widget.setCurrentIndex(widget.currentIndex()+1)



class MBL(QDialog):
    def __init__(self,LID):
        super(MBL,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\hcd1.ui",self)
        self.deluse.clicked.connect(lambda: self.gotodeluse(self.LID))
        self.gb.clicked.connect(self.gotobloan)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM bloan WHERE LoanID = %s'
        params=(LID,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(str(result[4]))
        self.F.setText(str(result[5]))
        self.G.setText(str(result[8]))
        self.H.setText(str(result[9]))
        self.I.setText(result[6])
        self.J.setText(result[7])
        self.LID = LID


    def gotobloans(self):
        bloans=BLoanPage()
        widget.addWidget(bloans)
        widget.setCurrentIndex(widget.currentIndex()+1)
    
    def gotodeluse(self,LID):
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='DELETE FROM bloan WHERE LoanID = %s'
        params=(LID,)
        cur.execute(query,params)
        mycon.commit()
        mycon.close()
       
        bdelaT=BDeletedT()
        widget.addWidget(bdelaT)
        widget.setCurrentIndex(widget.currentIndex()+1)



class BDeletedT(QDialog):
    def __init__(self):
        super(BDeletedT,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\delabl.ui",self)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.gb.clicked.connect(self.gotobloans)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)
        

    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobloans(self):
        bloans=BLoanPage()
        widget.addWidget(bloans)
        widget.setCurrentIndex(widget.currentIndex()+1)



class SeekBL(QDialog):
    def __init__(self):
        super(SeekBL,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\seekbloan.ui",self)
        self.tim.setMinimum(1)
        self.tim_2.setMinimum(500000)
        self.tim_2.setMaximum(1000000000)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.ba32.clicked.connect(self.gotobloans)
        self.logout.clicked.connect(self.gotologin)
        self.seekbl.clicked.connect(self.gotoseekbl)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobloans(self):
        bloans=BLoanPage()
        widget.addWidget(bloans)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoseekbl(self):
        CN=self.fir.text()
        RC=self.las.text()
        CO=self.CO.text()
        PNo=self.Pno.text()
        val=self.tim.value()
        amo=self.tim_2.value()
        Ano=self.lid.text()
        APIN=self.lkey.text()
        lid=random.randint(10*7,(10*8)-1)
        lpass=random.randint(1000,9999)
        interest=10
        dueAmount=(amo*interest*val)/100
        stat='pending'

        if len(CN)==0 or len(RC)==0 or len(CO)==0 or len(PNo)==0 or val==0 or amo==0 or len(Ano)==0 or len(APIN)==0:
            self.errorA.setText("Please fill all the fields!")
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        bloan=[CN,RC,CO,PNo,val,amo,Ano,APIN,interest,dueAmount,lid,lpass]
        query="INSERT INTO bloan VALUES ('{0}','{1}','{2}','{3}',{4},{5},{6},{7},{8},{9},'{10}','{11}','{12}')".format(CN,RC,CO,PNo,val,amo,lid,lpass,interest,dueAmount,Ano,APIN,stat)
        cur.execute(query)
        mycon.commit()
        query = 'UPDATE accinfo SET balance = balance + %s WHERE accountno = %s'
        params = (amo, Ano)
        cur.execute(query, params)
        mycon.commit()
        mycon.close()

        approvedbl=BLApproved(lid)
        widget.addWidget(approvedbl)
        widget.setCurrentIndex(widget.currentIndex()+1)



class BLApproved(QDialog):
    def __init__(self,lid):
        super(BLApproved,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\approvedbl.ui",self)
        self.gb.clicked.connect(self.gotobloans)
        qpixmap1 = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-17 192235.png")
        self.label_2.setPixmap(qpixmap1)
        
        

    def gotosetm1(self):
        self.errorA.setText("Cannot switch options now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobloans(self):
        bloans=BLoanPage()
        widget.addWidget(bloans)
        widget.setCurrentIndex(widget.currentIndex()+1)



class HCare(QDialog):
    def __init__(self):
        super(HCare,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\buss.ui",self)
        self.ba20.clicked.connect(self.gotobuzz)
        self.personal.clicked.connect(self.gotopersonal)
        self.nri.clicked.connect(self.gotonri)
        self.buzz.clicked.connect(self.gotobuzz)
        self.agri.clicked.connect(self.gotoagripage)
        self.about.clicked.connect(self.gotoaboutus)
        self.logout.clicked.connect(self.gotologin)
        self.seekl.clicked.connect(self.seekh)
        self.loans.clicked.connect(self.vhc)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 135115.png")
        self.label_2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 135301.png")
        self.label_3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotopersonal(self):
        personal=PersonalPage()
        widget.addWidget(personal)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotointernational(self):
        inter=InternationalPage()
        widget.addWidget(inter)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1)   


    def gotoaboutus(self):
        aboutus=AboutUsPage()
        widget.addWidget(aboutus)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def seekh(self):
        seekhcare=SeekHC()
        widget.addWidget(seekhcare)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def vhc(self):
        vhc=VHC()
        widget.addWidget(vhc)
        widget.setCurrentIndex(widget.currentIndex()+1)



class VHC(QDialog):
    def __init__(self):
        super(VHC,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\enterbhc1.ui",self)
        self.ba12.clicked.connect(self.gotohcare)
        self.openac.clicked.connect(self.hcd)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotohcare(self):
        hcare=HCare()
        widget.addWidget(hcare)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def hcd(self):
        PID=self.lid.text()
        PK=self.lkey.text()

        if len(PID)==0 or len(PK)==0:
            self.errorA.setText("Please enter all the fields!")

        else:
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            enter=[PID,PK]
            query='SELECT pk,status from healthcare WHERE pid=%s'
            params=(PID,)
            cur.execute(query,params)
            result=cur.fetchone()
            mycon.close()

            if str(result[0])!=PK:
                self.errorA.setText("Invalid Account Number or PIN!")
            
            elif result[1]=='pending':
                rs=ReqSub()
                widget.addWidget(rs)
                widget.setCurrentIndex(widget.currentIndex()+1)

            else:
                mhc=MHC(PID)
                widget.addWidget(mhc)
                widget.setCurrentIndex(widget.currentIndex()+1)



class MHC(QDialog):
    def __init__(self,PID):
        super(MHC,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\hcd1.ui",self)
        self.deluse.clicked.connect(lambda: self.gotodeluse(self.PID))
        self.gb.clicked.connect(self.gotohcare)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM healthcare WHERE PID = %s'
        params=(PID,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(str(result[4]))
        self.F.setText(str(result[5]))
        self.G.setText(result[6])
        self.H.setText(str(result[7]))
        self.PID = PID


    def gotohcare(self):
        hcare=HCare()
        widget.addWidget(hcare)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotodeluse(self,PID):
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='DELETE FROM healthcare WHERE pid = %s'
        params=(PID,)
        cur.execute(query,params)
        mycon.commit()
        mycon.close()
       
        hdelaT=HDeletedT()
        widget.addWidget(hdelaT)
        widget.setCurrentIndex(widget.currentIndex()+1)



class HDeletedT(QDialog):
    def __init__(self):
        super(HDeletedT,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\delahc.ui",self)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.gb.clicked.connect(self.hcare)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)
        

    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotohcare(self):
        hcare=HCare()
        widget.addWidget(hcare)
        widget.setCurrentIndex(widget.currentIndex()+1)



class SeekHC(QDialog):
    def __init__(self):
        super(SeekHC,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\seekhc.ui",self)
        self.tim.setMinimum(1)
        self.tim_2.setMinimum(20000)
        self.tim_2.setMaximum(1000000000)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.ba32.clicked.connect(self.gotohcare)
        self.logout.clicked.connect(self.gotologin)
        self.seekbl.clicked.connect(self.gotoissuehcare)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)
        

    def gotohcare(self):
        hcare=HCare()
        widget.addWidget(hcare)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoissuehcare(self):
        CN=self.fir.text()
        RC=self.las.text()
        CO=self.CO.text()
        PNo=self.Pno.text()
        NOE=self.tim.value()
        amo=self.tim_2.value()
        pid=self.pid.text()
        pk=self.pk.text()
        stat='pending'

        if len(CN)==0 or len(RC)==0 or len(CO)==0 or len(PNo)==0 or NOE==1 or amo==0 or len(pid)==0 or len(pk)==0:
            self.errorA.setText("Please fill all the fields!")
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        hcare=[CN,RC,CO,PNo,NOE,amo,pid,pk,stat]
        query="INSERT INTO healthcare VALUES ('{0}','{1}','{2}','{3}',{4},{5},'{6}','{7}','{8}')".format(CN,RC,CO,PNo,NOE,amo,pid,pk,stat)
        cur.execute(query)
        mycon.commit()
        mycon.close()

        rs=ReqSub()
        widget.addWidget(rs)
        widget.setCurrentIndex(widget.currentIndex()+1)



class HCApproved(QDialog):
    def __init__(self,pid):
        super(HCApproved,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\approvedhc.ui",self)
        self.deluse.clicked.connect(self.gotohcare)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM healthcare WHERE pid = %s'
        params=(pid,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(str(result[4]))
        self.F.setText(str(result[5]))
        self.G.setText(result[6])
        self.H.setText(str(result[7]))


    def gotosetm1(self):
        self.errorB.setText("Cannot switch options now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotohcare(self):
        hcare=HCare()
        widget.addWidget(hcare)
        widget.setCurrentIndex(widget.currentIndex()+1)



class NRIPage(QDialog):
    def __init__(self):
        super(NRIPage,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\nri.ui",self)
        self.ba13.clicked.connect(self.gotobankmain)
        self.personal.clicked.connect(self.gotopersonal)
        self.buzz.clicked.connect(self.gotobuzz)
        self.agri.clicked.connect(self.gotoagripage)
        self.about.clicked.connect(self.gotoaboutus)
        self.logout.clicked.connect(self.gotologin)
        self.accounts.clicked.connect(self.gotocnri)
        self.loans_2.clicked.connect(self.gotonriloan)
        self.rem.clicked.connect(self.gotorem)
        self.inv.clicked.connect(self.gotomna)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 101803.png")
        self.label_2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 102430.png")
        self.label_3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 103132.png")
        self.label_5.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 103719.png")
        self.label_6.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotopersonal(self):
        personal=PersonalPage()
        widget.addWidget(personal)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobankmain(self):
        bmain=BankMainPage()
        widget.addWidget(bmain)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotointernational(self):
        inter=InternationalPage()
        widget.addWidget(inter)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1) 


    def gotoaboutus(self):
        aboutus=AboutUsPage()
        widget.addWidget(aboutus)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)

    
    def gotonriloan(self):
        nril=NriLoanMenu()
        widget.addWidget(nril)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotorem(self):
        rem=RemPage()
        widget.addWidget(rem)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotocnri(self):
        cnri=CreateNRI()
        widget.addWidget(cnri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotomna(self):
        mna=MangNA()
        widget.addWidget(mna)
        widget.setCurrentIndex(widget.currentIndex()+1)



class MangNA(QDialog):
    def __init__(self):
        super(MangNA,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\enterna.ui",self)
        self.ba12.clicked.connect(self.gotonri)
        self.openac.clicked.connect(self.enteringn)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def enteringn(self):
        Anumber=self.accname.text()
        PIN=self.PIN.text()

        if len(Anumber)==0 or len(PIN)==0:
            self.errorA.setText("Please enter all the fields!")

        else:
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            enter=[Anumber,PIN]
            query='SELECT status from nri WHERE ANumber=%s'
            params=(Anumber,)
            cur.execute(query,params)
            result=cur.fetchone()[0]
            mycon.close()
            
            if result[1]=='pending':
                rs=ReqSub()
                widget.addWidget(rs)
                widget.setCurrentIndex(widget.currentIndex()+1)
                  
            else:
                mnacc=MNAcc(Anumber)
                widget.addWidget(mnacc)
                widget.setCurrentIndex(widget.currentIndex()+1)



class MNAcc(QDialog):
    def __init__(self,Anumber):
        super(MNAcc,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\mnacc.ui",self)
        self.ba1.clicked.connect(self.gotoman)
        self.deluse.clicked.connect(self.gotoman)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM nri WHERE ANumber = %s'
        params=(Anumber,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C_2.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(result[4])
        self.F.setText(str(result[5]))
        self.G.setText(str(result[6]))
        self.H.setText(str(result[7]))
        self.I.setText(result[8])
        self.J.setText(result[9])
        self.account_number = Anumber


    def gotoman(self):
        mg=ManageAcc()
        widget.addWidget(mg)
        widget.setCurrentIndex(widget.currentIndex()+1)



class CreateNRI(QDialog):
    def __init__(self):
        super(CreateNRI,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\opennriaccount.ui",self)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.openac.clicked.connect(self.gotoaccountopen)
        self.ba12.clicked.connect(self.gotonri)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)

        
    def gotoaccountopen(self):
        AName=self.accname.text()
        AName2=self.accname2.text()
        Atype=self.comboBox.currentText()
        ANumber=random.randint(10**11, (10**12)-1)
        PANnumber=self.pan.text()
        Nominee=self.nom.text()
        StartingAmount=self.samt.value()
        PIN=random.randint(10**3, (10**4)-1)
        country=self.city.text()
        zip=self.zip.text()
        stat='pending'
        
        if len(AName)==0 or len(Atype)==0 or len(PANnumber)==0 or len(Nominee)==0 or StartingAmount==0 or len(country)==0 or len(zip)==0:
            self.error2_2.setText("Please enter all inputs")

        else:
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            accountess=[ANumber,PIN]
            query="INSERT INTO accounts VALUES ('{0}','{1}')".format(ANumber,PIN)
            cur.execute(query)
            mycon.commit()
            
            NRIAccountinfo=[AName,AName2,Nominee,Atype,PANnumber,StartingAmount,ANumber,PIN,country,zip,stat]
            query="INSERT INTO nri VALUES('{0}','{1}','{2}','{3}','{4}',{5},'{6}','{7}','{8}','{9}','{10}')".format(AName,AName2,Nominee,Atype,PANnumber,StartingAmount,ANumber,PIN,country,zip,stat)
            cur.execute(query)
            mycon.commit()
            mycon.close

            rs=ReqSub()
            widget.addWidget(rs)
            widget.setCurrentIndex(widget.currentIndex()+1)



class RemPage(QDialog):
    def __init__(self):
        super(RemPage,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\transferrm.ui",self)
        self.ba20.clicked.connect(self.gotonri)
        self.nri.clicked.connect(self.gotonri)
        self.buzz.clicked.connect(self.gotobuzz)
        self.agri.clicked.connect(self.gotoagripage)
        self.about.clicked.connect(self.gotoaboutus)
        self.logout.clicked.connect(self.gotologin)
        self.tm.clicked.connect(self.transferrmon)
        self.mgt.clicked.connect(self.gotomgr)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 133558.png")
        self.label_2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 134116.png")
        self.label_3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)
   

    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotointernational(self):
        inter=InternationalPage()
        widget.addWidget(inter)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotocards(self):
        card=CardPage()
        widget.addWidget(card)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoaboutus(self):
        aboutus=AboutUsPage()
        widget.addWidget(aboutus)
        widget.setCurrentIndex(widget.currentIndex()+1)

       
    def gotoaccounts(self):
        accounts=AccountPage()
        widget.addWidget(accounts)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def transferrmon(self):
        tmon=TransferRMoney()
        widget.addWidget(tmon)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotomgr(self):
        mgr=MangR()
        widget.addWidget(mgr)
        widget.setCurrentIndex(widget.currentIndex()+1)



class MangR(QDialog):
    def __init__(self):
        super(MangR,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\entert.ui",self)
        self.ba12.clicked.connect(self.gotorem)
        self.openac.clicked.connect(self.remd)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotorem(self):
        rem=RemPage()
        widget.addWidget(rem)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def remd(self):
        tid=self.accname.text()

        if len(tid)==0:
            self.errorA.setText("Please enter all the fields!")

        else:
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            enter=[tid]
            query='SELECT tid from remitt WHERE tid=%s'
            params=(tid,)
            cur.execute(query,params)
            result=cur.fetchone()[0]
            mycon.close()

            if str(result)!=tid:
                self.errorA.setText("Invalid Transfer ID!")

            else:
                rdet=RD(tid)
                widget.addWidget(rdet)
                widget.setCurrentIndex(widget.currentIndex()+1)



class RD(QDialog):
    def __init__(self,tid):
        super(RD,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\rd1.ui",self)
        self.deluse.clicked.connect(lambda: self.gotodeluse(self.tid))
        self.gb.clicked.connect(self.gotorem)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM remitt WHERE tid = %s'
        params=(tid,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C_2.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(result[4])
        self.F.setText(result[5])
        self.G_2.setText(result[6])
        self.G.setText(str(result[7]))
        self.H.setText(str(result[8]))


    def gotorem(self):
        rem=RemPage()
        widget.addWidget(rem)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotodeluse(self,tid):
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='DELETE FROM remitt WHERE tid = %s'
        params=(tid,)
        cur.execute(query,params)
        mycon.commit()
        mycon.close()
       
        RdelaT=RDeletedT()
        widget.addWidget(RdelaT)
        widget.setCurrentIndex(widget.currentIndex()+1)



class RDeletedT(QDialog):
    def _init__(self):
        super(DeletedT,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\rcancel.ui",self)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.gb.clicked.connect(self.gotorem)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotorem(self):
        rem=RemPage()
        widget.addWidget(rem)
        widget.setCurrentIndex(widget.currentIndex()+1)



class TransferRMoney(QDialog):
    def __init__(self):
        super(TransferRMoney,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\remitt.ui",self)
        self.tim_2.setMaximum(100000000)
        self.ba21.clicked.connect(self.gotorem)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.seek.clicked.connect(self.transferring)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)

       
    def gotorem(self):
        rem=RemPage()
        widget.addWidget(rem)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gototransferpage(self):
        transferpage=TransferPage()
        widget.addWidget(transferpage)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def transferring(self):
        SN=self.fir.text()
        SAN=self.fir_2.text()
        SPIN=self.las.text()
        amo=self.tim_2.value()
        SC=self.las_4.text()
        BN=self.Pno.text()
        BAN=self.Pno_2.text()
        BKN=self.las_2.text()
        BI=self.las_3.text()
        RC=self.las_5.text()
        BPIN=1001
        ttype='NRI'
        tid=random.randint(10*5,(10*6)-1)
        
        if len(SN)==0 or len(SAN)==0 or len(SPIN)==0 or amo==0 or len(SC)==0 or len(BN)==0 or len(BAN)==0 or len(BKN)==0 or len(BI)==0:
            self.errorA.setText("Please fill all the fields!")
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()

        query0="SELECT IFSC from accreposit where AccountNo = %s"
        params=(BAN,)
        cur.execute(query0,params)
        result=cur.fetchone()
        if(result!=BI):
            self.errorA.setText("Beneficier Account cannot be validated!")

        query1="INSERT INTO remitt VALUES ('{0}','{1}','{2}',{3},'{4}','{5}','{6}','{7}','{8}','{9}',{10},'{11}',{12})".format(SN,SAN,SPIN,SC,BN,BAN,BPIN,BKN,RC,BI,amo,ttype,tid)
        cur.execute(query1)
        mycon.commit()

        query = 'UPDATE accinfo SET balance = balance - %s WHERE accountno = %s'
        params = (amo, SAN)
        cur.execute(query, params)
        mycon.commit()
        mycon.close()

        start_time = time.time()
        while True:
            wait1=Wait1()
            widget.addWidget(wait1)
            widget.setCurrentIndex(widget.currentIndex()+1)
            elapsed_time = time.time() - start_time
            if elapsed_time >= 300:  
                break
        
        rd=RemD(tid)
        widget.addWidget(rd)
        widget.setCurrentIndex(widget.currentIndex()+1)



class Wait1(QDialog):
    def __init__(self):
        super(Wait,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\wait.ui",self)
        self.deluse.clicked.connect(self.gotorem)
        qpixmap1 = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-22 202710.png")
        self.label_2.setPixmap(qpixmap1)


    def gotorem(self):
        rem=RemPage()
        widget.addWidget(rem)
        widget.setCurrentIndex(widget.currentIndex()+1)



class RemD(QDialog):
    def __init__(self,tid):
        super(RemD,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\remd.ui",self)
        self.deluse.clicked.connect(self.gotorem)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM remitt WHERE tid = %s'
        params=(tid,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A_2.setText(result[0])
        self.B.setText(result[1])
        self.B_2.setText(result[3])
        self.C.setText(result[4])
        self.D.setText(result[5])
        self.E.setText(result[7])
        self.E_2.setText(result[8])
        self.F.setText(result[11])
        self.G.setText(str(result[10]))
        self.H.setText(result[12])


    def gotorem(self):
        rem=RemPage()
        widget.addWidget(rem)
        widget.setCurrentIndex(widget.currentIndex()+1)



class NriLoanMenu(QDialog):
    def __init__(self):
        super(NriLoanMenu,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\nriloanmenu.ui",self)
        self.ba20.clicked.connect(self.gotonri)
        self.personal.clicked.connect(self.gotopersonal)
        self.nri.clicked.connect(self.gotonri)
        self.buzz.clicked.connect(self.gotobuzz)
        self.agri.clicked.connect(self.gotoagripage)
        self.about.clicked.connect(self.gotoaboutus)
        self.logout.clicked.connect(self.gotologin)
        self.seekl.clicked.connect(self.nriloan)
        self.loans.clicked.connect(self.gotonld)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 132534.png")
        self.label_2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 132855.png")
        self.label_3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)

        
    def gotopersonal(self):
        personal=PersonalPage()
        widget.addWidget(personal)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotointernational(self):
        inter=InternationalPage()
        widget.addWidget(inter)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1)   


    def gotoaboutus(self):
        aboutus=AboutUsPage()
        widget.addWidget(aboutus)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def nriloan(self):
        nril=NriLoan()
        widget.addWidget(nril)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotonld(self):
            nld=NLD()
            widget.addWidget(nld)
            widget.setCurrentIndex(widget.currentIndex()+1)



class NLD(QDialog):
    def __init__(self):
        super(NLD,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\enternl.ui",self)
        self.ba12.clicked.connect(self.gotonri)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.openac.clicked.connect(self.gotovnld)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotovnld(self):
        LPass=self.lid.text()
        if len(LPass)==0:
         self.errorA.setText("Please fill all the fields!")
         
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT status FROM nriloan WHERE GPNo = %s'
        params=(LPass,)
        cur.execute(query,params)
        result=cur.fetchone()

        if result!='pending':
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            query='SELECT * FROM nriloan WHERE GPNo = %s'
            params=(LPass,)
            cur.execute(query,params)
            result=cur.fetchone()
            self.A.setText(result[0])
            self.B.setText(result[1])
            self.C.setText(result[2])
            self.D.setText(str(result[3]))
            self.E.setText(result[6])
            self.F.setText(str(result[7]))
            self.G.setText(str(result[8]))
            self.H.setText(str(result[9]))
            self.I.setText(result[11])
            self.J.setText(result[12])

        else:
            approved=NlApproved()
            widget.addWidget(approved)
            widget.setCurrentIndex(widget.currentIndex()+1)



class NriLoan(QDialog):
    def __init__(self):
        super(NriLoan,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\nriloan.ui",self)
        self.tim.setMinimum(1)
        self.tim_2.setMinimum(100000)
        self.tim_2.setMaximum(1000000000)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.ba21.clicked.connect(self.gotonri)
        self.logout.clicked.connect(self.gotologin)
        self.seek.clicked.connect(self.loannappr)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)

    
    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def loannappr(self):
        FN=self.fir.text()
        LN=self.las.text()
        country=self.cor.text()
        PNo=self.Pno.text()
        GPNo=self.Pno_3.text()
        GN=self.gna.text()
        dur=self.tim.value()
        pamo=self.tim_2.value()
        Rate=0
        SI=0
        damo=0
        Ano=self.lid.text()
        APIN=self.lkey.text()
        lid=random.randint(10*7,(10*8)-1)
        lpass=random.randint(1000,9999)
        stat='pending'

        if len(FN)==0:
            self.errorA.setText("Please fill all the fields!")
        Rate=5
        SI=(pamo*5*dur)/100    
        damo=pamo+SI
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        nriloan=[FN,LN,PNo,GN,GPNo,country,dur,pamo,SI,damo,Rate,lid,lpass,Ano,APIN]
        query="INSERT INTO nriloan VALUES ('{0}','{1}','{2}','{3}','{4}','{5}',{6},{7},{8},{9},{10},{11},{12},'{13}','{14}','{15}')".format(FN,LN,PNo,GN,GPNo,country,dur,pamo,SI,damo,Rate,lid,lpass,Ano,APIN,stat)
        cur.execute(query)
        mycon.commit()
        query = 'UPDATE accinfo SET balance = balance + %s WHERE accountno = %s'
        params = (pamo, Ano)
        cur.execute(query, params)
        mycon.commit()
        mycon.close()


        approved=NlApproved(lid)
        widget.addWidget(approved)
        widget.setCurrentIndex(widget.currentIndex()+1)



class NlApproved(QDialog):
    def __init__(self,lid):
        super(NlApproved,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\approvednl.ui",self)
        self.gb.clicked.connect(self.gotonri)
        qpixmap1 = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-17 192235.png")
        self.label_2.setPixmap(qpixmap1)

        
    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)



class PersonalPage(QDialog):
    def __init__(self):
        super(PersonalPage,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\personal.ui",self)
        self.ba12.clicked.connect(self.gotoBankMain)
        self.nri.clicked.connect(self.gotonri)
        self.buzz.clicked.connect(self.gotobuzz)
        self.agri.clicked.connect(self.gotoagripage)
        self.about.clicked.connect(self.gotoaboutus)
        self.logout.clicked.connect(self.gotologin)
        self.a.clicked.connect(self.gotoaccounts)
        self.l.clicked.connect(self.gotoperloans)
        self.c.clicked.connect(self.gotocards)
        self.i.clicked.connect(self.gotoinvest)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 094542.png")
        self.label_3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 093906.png")
        self.label_2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 095534.png")
        self.label_5.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 100708.png")
        self.label_6.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)

        
    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoBankMain(self):
        bmain=BankMainPage()
        widget.addWidget(bmain)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotointernational(self):
        inter=InternationalPage()
        widget.addWidget(inter)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1)   


    def gotocards(self):
        card=CardPage()
        widget.addWidget(card)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoaboutus(self):
        aboutus=AboutUsPage()
        widget.addWidget(aboutus)
        widget.setCurrentIndex(widget.currentIndex()+1)

    
    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)
        

    def gotoperloans(self):
        perloans=PersonalLoans()
        widget.addWidget(perloans)
        widget.setCurrentIndex(widget.currentIndex()+1)   


    def gotoaccounts(self):
        accounts=AccountPage()
        widget.addWidget(accounts)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoinvest(self):
        invest=InvestPage()
        widget.addWidget(invest)
        widget.setCurrentIndex(widget.currentIndex()+1) 



class InvestPage(QDialog):
    def __init__(self):
        super(InvestPage,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\investm.ui",self)
        self.ba14.clicked.connect(self.gotopersonal)
        self.nri.clicked.connect(self.gotonri)
        self.buzz.clicked.connect(self.gotobuzz)
        self.agri.clicked.connect(self.gotoagripage)
        self.about.clicked.connect(self.gotoaboutus)
        self.logout.clicked.connect(self.gotologin)
        self.fd.clicked.connect(self.gotofd)
        self.rd.clicked.connect(self.gotord)
        self.fd_2.clicked.connect(self.gotoefd)
        self.rd_2.clicked.connect(self.gotoerd)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 121339.png")
        self.label_2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 121738.png")
        self.label_3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotopersonal(self):
        personal=PersonalPage()
        widget.addWidget(personal)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoBankMain(self):
        bmain=BankMainPage()
        widget.addWidget(bmain)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotointernational(self):
        inter=InternationalPage()
        widget.addWidget(inter)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1)   


    def gotocards(self):
        card=CardPage()
        widget.addWidget(card)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoaboutus(self):
        aboutus=AboutUsPage()
        widget.addWidget(aboutus)
        widget.setCurrentIndex(widget.currentIndex()+1)

    
    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)
        

    def gotoperloans(self):
        perloans=PersonalLoans()
        widget.addWidget(perloans)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoaccounts(self):
        accounts=AccountPage()
        widget.addWidget(accounts)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoinvest(self):
        invest=InvestPage()
        widget.addWidget(invest)
        widget.setCurrentIndex(widget.currentIndex()+1) 


    def gotofd(self):
        fd=FixedDeposit()
        widget.addWidget(fd)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotord(self):
        rd=RecurrDeposit()
        widget.addWidget(rd)
        widget.setCurrentIndex(widget.currentIndex()+1)
    

    def gotoefd(self):
        efd=EFD()
        widget.addWidget(efd)
        widget.setCurrentIndex(widget.currentIndex()+1)
     

    def gotoerd(self):
        erd=ERD()
        widget.addWidget(erd)
        widget.setCurrentIndex(widget.currentIndex()+1)



class EFD(QDialog):
    def __init__(self):
        super(EFD,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\enterfd.ui",self)
        self.openac.clicked.connect(self.gotoFD1)
        self.ba12.clicked.connect(self.gotoinvest)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)



    def gotoinvest(self):
        invest=InvestPage()
        widget.addWidget(invest)
        widget.setCurrentIndex(widget.currentIndex()+1) 


    def gotoFD1(self):
        pvkey=self.lid.text()
        fd1=FD1(pvkey)
        widget.addWidget(fd1)
        widget.setCurrentIndex(widget.currentIndex()+1)



class FD1(QDialog):
    def __init__(self,pvkey):
        super(FD1,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\fdd.ui",self)
        self.deluse.clicked.connect(self.gotoinvest)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM fd where Passcode = %s'
        params=(pvkey,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(str(result[2]))
        self.D.setText(result[3])
        self.E.setText(result[4])
        self.F.setText(result[5])
        self.G.setText(str(result[6]))
        self.H.setText(str(result[8]))
        self.I.setText(result[7])
        self.J.setText(str(result[9]))
        self.K.setText(str(result[10]))
        

    def gotoinvest(self):
        invest=InvestPage()
        widget.addWidget(invest)
        widget.setCurrentIndex(widget.currentIndex()+1) 



class FixedDeposit(QDialog):
    def __init__(self):
        super(FixedDeposit,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\fd.ui",self)
        self.tim_2.setMaximum(1000000000)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.ba21.clicked.connect(self.gotoinvest)
        self.seek.clicked.connect(self.investing)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoinvest(self):
        invest=InvestPage()
        widget.addWidget(invest)
        widget.setCurrentIndex(widget.currentIndex()+1)      


    def investing(self):
        Ano=self.fir.text()
        APin=self.las.text()
        amo=self.tim_2.value()
        email=self.fir_5.text()
        NoP=self.fir_2.text()
        Pno=self.fir_3.text()
        per=self.tim_3.value()
        passcode=self.fir_6.text()
        Pid=random.randint(10*7,(10*8)-1)
        passw=random.randint(1000,9999)
        interest=8
        Return=amo+((7*amo*per)/100)

        if len(Ano)==0 or len(APin)==0 or amo==0 or len(email)==0 or len(NoP)==0 or len(Pno)==0 or per==0 or len(passcode)==0:
            self.errorA.setText("Please fill all the fields!")
            
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        fd=[Ano,APin,amo,email,NoP,Pno,per,passcode,Pid,passw,interest,Return]
        query="INSERT INTO fd VALUES ('{0}','{1}',{2},'{3}','{4}','{5}',{6},'{7}',{8},{9},{10},{11})".format(Ano,APin,amo,email,NoP,Pno,per,passcode,Pid,passw,interest,Return)
        cur.execute(query)
        mycon.commit()
        query = 'UPDATE accinfo SET balance = balance - %s WHERE accountno = %s'
        params = (amo, Ano)
        cur.execute(query, params)
        mycon.commit()
        mycon.close()

        fdd=FDD(Ano)
        widget.addWidget(fdd)
        widget.setCurrentIndex(widget.currentIndex()+1)



class ERD(QDialog):
    def __init__(self):
        super(ERD,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\enterfd.ui",self)
        self.openac.clicked.connect(self.gotoRD1)
        self.ba12.clicked.connect(self.gotoinvest)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)



    def gotoinvest(self):
        invest=InvestPage()
        widget.addWidget(invest)
        widget.setCurrentIndex(widget.currentIndex()+1) 


    def gotoRD1(self):
        pvk=self.lid.text()
        fd1=FD1(pvk)
        widget.addWidget(fd1)
        widget.setCurrentIndex(widget.currentIndex()+1)



class RD1(QDialog):
    def __init__(self,pvk):
        super(RD1,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\rdd.ui",self)
        self.deluse.clicked.connect(self.gotoinvest)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM rd where Passcode = %s'
        params=(pvk,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(str(result[2]))
        self.D.setText(result[3])
        self.E.setText(result[4])
        self.F.setText(result[5])
        self.G.setText(str(result[6]))
        self.H.setText(str(result[8]))
        self.I.setText(result[7])
        self.J.setText(str(result[9]))
        self.K.setText(str(result[10]))


    def gotoinvest(self):
        invest=InvestPage()
        widget.addWidget(invest)
        widget.setCurrentIndex(widget.currentIndex()+1)
        



class FDD(QDialog):
    def __init__(self,Ano):
        super(FDD,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\fdd.ui",self)
        self.deluse.clicked.connect(self.gotoinvest)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM fd where Ano = %s'
        params=(Ano,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(str(result[2]))
        self.D.setText(result[3])
        self.E.setText(result[4])
        self.F.setText(result[5])
        self.G.setText(str(result[6]))
        self.H.setText(str(result[8]))
        self.I.setText(result[7])
        self.J.setText(str(result[9]))
        self.K.setText(str(result[10]))
        

    def gotoinvest(self):
        invest=InvestPage()
        widget.addWidget(invest)
        widget.setCurrentIndex(widget.currentIndex()+1) 



class RecurrDeposit(QDialog):
    def __init__(self):
        super(RecurrDeposit,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\rd.ui",self)
        self.tim_2.setMaximum(1000000000)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.ba21.clicked.connect(self.gotoinvest)
        self.seek.clicked.connect(self.investing)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoinvest(self):
        invest=InvestPage()
        widget.addWidget(invest)
        widget.setCurrentIndex(widget.currentIndex()+1)  


    def investing(self):
        Ano=self.fir.text()
        APin=self.las.text()
        amo=self.tim_2.value()
        email=self.fir_5.text()
        NoP=self.fir_2.text()
        Pno=self.fir_3.text()
        per=self.tim_3.value()
        passcode=self.fir_6.text()
        Pid=random.randint(10*7,(10*8)-1)
        passw=random.randint(1000,9999)
        interest=7
        Return=amo+((7*amo*per)/100)

        if len(Ano)==0 or len(APin)==0 or amo==0 or len(email)==0 or len(NoP)==0 or len(Pno)==0 or per==0 or len(passcode)==0:
            self.errorA.setText("Please fill all the fields!")
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        rd=[Ano,APin,amo,email,NoP,Pno,per,passcode,Pid,passw,interest,Return]
        query="INSERT INTO rd VALUES ('{0}','{1}',{2},'{3}','{4}','{5}',{6},'{7}',{8},{9},{10},{11})".format(Ano,APin,amo,email,NoP,Pno,per,passcode,Pid,passw,interest,Return)
        cur.execute(query)
        mycon.commit()
        query = 'UPDATE accinfo SET balance = balance - %s WHERE accountno = %s'
        params = (amo, Ano)
        cur.execute(query, params)
        mycon.commit()
        mycon.close()

        rdd=RDD(Ano)
        widget.addWidget(rdd)
        widget.setCurrentIndex(widget.currentIndex()+1)



class RDD(QDialog):
    def __init__(self,Ano):
        super(RDD,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\rdd.ui",self)
        self.deluse.clicked.connect(self.gotoinvest)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM rd where Ano = %s'
        params=(Ano,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(str(result[2]))
        self.D.setText(result[3])
        self.E.setText(result[4])
        self.F.setText(result[5])
        self.G.setText(str(result[6]))
        self.H.setText(str(result[8]))
        self.I.setText(result[7])
        self.J.setText(str(result[9]))
        self.K.setText(str(result[10]))


    def gotoinvest(self):
        invest=InvestPage()
        widget.addWidget(invest)
        widget.setCurrentIndex(widget.currentIndex()+1) 


        
class AccountPage(QDialog):
    def __init__(self):
        super(AccountPage,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\paccounts.ui",self)
        self.ba12.clicked.connect(self.gotopersonal)
        self.personal.clicked.connect(self.gotopersonal)
        self.nri.clicked.connect(self.gotonri)
        self.buzz.clicked.connect(self.gotobuzz)
        self.agri.clicked.connect(self.gotoagripage)
        self.about.clicked.connect(self.gotoaboutus)
        self.logout.clicked.connect(self.gotologin)
        self.oac.clicked.connect(self.gotocreacc)
        self.mt.clicked.connect(self.gototransferpage)
        self.md.clicked.connect(self.gotodeposit)
        self.ma.clicked.connect(self.gotoman)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 112124.png")
        self.label_2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 112744.png")
        self.label_3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 113311.png")
        self.label_5.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 114057.png")
        self.label_6.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotopersonal(self):
        personal=PersonalPage()
        widget.addWidget(personal)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotointernational(self):
        inter=InternationalPage()
        widget.addWidget(inter)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoaboutus(self):
        aboutus=AboutUsPage()
        widget.addWidget(aboutus)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotocreacc(self):
        creacc=OpenAccount()
        widget.addWidget(creacc)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gototransferpage(self):
        transferpage=TransferPage()
        widget.addWidget(transferpage)
        widget.setCurrentIndex(widget.currentIndex()+1)
    

    def gotodeposit(self):
        deposit=DepositPage()
        widget.addWidget(deposit)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoman(self):
        mg=ManageAcc()
        widget.addWidget(mg)
        widget.setCurrentIndex(widget.currentIndex()+1)



class ManageAcc(QDialog):
    def __init__(self):
        super(ManageAcc,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\enter.ui",self)
        self.ba12.clicked.connect(self.gotoaccounts)
        self.openac.clicked.connect(self.entering)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotoaccounts(self):
        accounts=AccountPage()
        widget.addWidget(accounts)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def entering(self):
        Anumber=self.accname.text()
        PIN=self.PIN.text()

        if len(Anumber)==0 or len(PIN)==0:
            self.errorA.setText("Please enter all the fields!")

        else:
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            enter=[Anumber,PIN]
            query='SELECT PIN from accounts WHERE AccountNumber=%s'
            params=(Anumber,)
            cur.execute(query,params)
            result=cur.fetchone()[0]
            mycon.close()

            if str(result)!=PIN:
                self.errorA.setText("Invalid Account Number or PIN!")

            else:
                macc=MAcc(Anumber)
                widget.addWidget(macc)
                widget.setCurrentIndex(widget.currentIndex()+1)  



class MAcc(QDialog):
    def __init__(self,Anumber):
        super(MAcc,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\macc.ui",self)
        self.ba1.clicked.connect(self.gotoman)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM accinfo WHERE accountno = %s'
        params=(Anumber,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C_2.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(result[4])
        self.F.setText(str(result[5]))
        self.G.setText(str(result[6]))
        self.H.setText(str(result[7]))
        self.I.setText(result[8])
        self.J.setText(result[9])
        self.account_number = Anumber


    def gotoman(self):
        mg=ManageAcc()
        widget.addWidget(mg)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotodel(self,Anumber):
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            query='DELETE FROM accinfo WHERE accountno = %s'
            params=(Anumber,)
            cur.execute(query,params)
            mycon.commit()
            query='DELETE FROM accounts where AccountNumber = %s'
            params=(Anumber,)
            cur.execute(query,params)
            mycon.commit()
            mycon.close()
       
            dela=Deleted()
            widget.addWidget(dela)
            widget.setCurrentIndex(widget.currentIndex()+1)



class Deleted(QDialog):
    def __init__(self):
        super(Deleted,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\delacc.ui",self)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.gb.clicked.connect(self.gotoman)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)

        
    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoman(self):
        mg=ManageAcc()
        widget.addWidget(mg)
        widget.setCurrentIndex(widget.currentIndex()+1)



class DepositPage(QDialog):
    def __init__(self):
        super(DepositPage,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\cb1.ui",self)
        self.personal.clicked.connect(self.gotopersonal)
        self.nri.clicked.connect(self.gotonri)
        self.buzz.clicked.connect(self.gotobuzz)
        self.agri.clicked.connect(self.gotoagripage)
        self.about.clicked.connect(self.gotoaboutus)
        self.logout.clicked.connect(self.gotologin)
        self.ba12.clicked.connect(self.gotoaccounts)
        self.openac.clicked.connect(self.gotovb)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotopersonal(self):
        personal=PersonalPage()
        widget.addWidget(personal)
        widget.setCurrentIndex(widget.currentIndex()+1)
    

    def gotovb(self):
        Ano=self.accname_2.text()
        pin=self.PIN.text()
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query="SELECT balance from accinfo where accountno = %s"
        params=(Ano,)
        cur.execute(query,params)


        vbal=VBAL(Ano)
        widget.addWidget(vbal)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotointernational(self):
        inter=InternationalPage()
        widget.addWidget(inter)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoaboutus(self):
        aboutus=AboutUsPage()
        widget.addWidget(aboutus)
        widget.setCurrentIndex(widget.currentIndex()+1)

        
    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1) 


    def gotoaccounts(self):
        accounts=AccountPage()
        widget.addWidget(accounts)
        widget.setCurrentIndex(widget.currentIndex()+1)

     
    def gotodepcd(self):
        gotodepcd=DepositCC()
        widget.addWidget(gotodepcd)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotodepdd(self):
        gotodepdd=DepositDD()
        widget.addWidget(gotodepdd)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotodd(self):
        gotodd=DepositDemD()
        widget.addWidget(gotodd)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotodcq(self):
        gotodcq=DepositChq()
        widget.addWidget(gotodcq)
        widget.setCurrentIndex(widget.currentIndex()+1)



class VBAL(QDialog):
    def __init__(self,Ano):
        super(VBAL,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\vbal.ui",self)
        self.gb.clicked.connect(self.gotoaccounts)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query="SELECT balance from accinfo where accountno = %s"
        params=(Ano,)
        cur.execute(query,params)
        result=str(cur.fetchone()[0])
        self.label_6.setText(result)


    def gotoaccounts(self):
        accounts=AccountPage()
        widget.addWidget(accounts)
        widget.setCurrentIndex(widget.currentIndex()+1)



class DepositChq(QDialog):
    def __init__(self):
        super(DepositChq,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\depositchq.ui",self)
        self.tim_2.setMaximum(1000000000)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.ba21.clicked.connect(self.gotodeposit)
        self.seek.clicked.connect(self.depositing)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotodeposit(self):
        deposit=DepositPage()
        widget.addWidget(deposit)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def depositing(self):
        ANO=self.fir.text()
        PIN=self.las.text()
        amo=self.tim_2.value()
        NODD=self.Pno_3.text()
        DD=self.typ.currentText()
        DDno=self.Pno.text()
        ALink=self.Pno_2.text()
        AName=self.Pno_4.text()
        through='Cheque Book'
     
        if len(ANO)==0 or len(PIN)==0 or amo==0 or len(NODD)==0 or len(DD)==0 or len(DDno)==0 or len(ALink)==0 or len(AName)==0:
            self.errorA.setText("Please fill all the fields!")
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        depositcd=[ANO,PIN,amo,NODD,DD,DDno,ALink,AName,through]
        query1="INSERT INTO depositbook VALUES ('{0}','{1}',{2},'{3}','{4}','{5}','{6}','{7}','{8}')".format(ANO,PIN,amo,NODD,DD,DDno,ALink,AName,through)
        cur.execute(query1)
        mycon.commit()
        query = 'UPDATE accinfo SET balance = balance + %s WHERE accountno = %s'
        params = (amo, ANO)
        cur.execute(query, params)
        mycon.commit()
        mycon.close()



class DepositDemD(QDialog):
    def __init__(self):
        super(DepositDemD,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\depositdemd.ui",self)
        self.tim_2.setMaximum(1000000000)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.ba21.clicked.connect(self.gotodeposit)
        self.seek.clicked.connect(self.depositing)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotodeposit(self):
        deposit=DepositPage()
        widget.addWidget(deposit)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def depositing(self):
        ANO=self.fir.text()
        PIN=self.las.text()
        amo=self.tim_2.value()
        NODD=self.Pno_3.text()
        DD=self.typ.currentText()
        DDno=self.Pno.text()
        ALink=self.Pno_2.text()
        AName=self.Pno_4.text()
        through='Demand Draft'
     
        if len(ANO)==0 or len(PIN)==0 or amo==0 or len(NODD)==0 or len(DD)==0 or len(DDno)==0 or len(ALink)==0 or len(AName)==0:
            self.errorA.setText("Please fill all the fields!")
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        depositcd=[ANO,PIN,amo,NODD,DD,DDno,ALink,AName,through]
        query1="INSERT INTO depositbook VALUES ('{0}','{1}',{2},'{3}','{4}','{5}','{6}','{7}','{8}')".format(ANO,PIN,amo,NODD,DD,DDno,ALink,AName,through)
        cur.execute(query1)
        mycon.commit()
        query = 'UPDATE accinfo SET balance = balance + %s WHERE accountno = %s'
        params = (amo, ANO)
        cur.execute(query, params)
        mycon.commit()
        mycon.close()



class DepositCC(QDialog):
    def __init__(self):
        super(DepositCC,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\depositcd.ui",self)
        self.tim_2.setMaximum(1000000000)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.ba21.clicked.connect(self.gotodeposit)
        self.seek.clicked.connect(self.depositing)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotodeposit(self):
        deposit=DepositPage()
        widget.addWidget(deposit)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def depositing(self):
        ANO=self.fir.text()
        PIN=self.las.text()
        amo=self.tim_2.value()
        NOC=self.Pno_3.text()
        Card=self.typ.currentText()
        Cno=self.Pno.text()
        CVV=self.Pno_2.text()
        expdt=self.Pno_4.text()
        through='Credit Card'
     
        if len(ANO)==0 or len(PIN)==0 or amo==0 or len(NOC)==0 or len(Card)==0 or len(Cno)==0 or len(CVV)==0 or len(expdt)==0:
            self.errorA.setText("Please fill all the fields!")
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        depositcd=[ANO,PIN,amo,NOC,Card,Cno,CVV,expdt,through]
        query1="INSERT INTO deposit VALUES ('{0}','{1}',{2},'{3}','{4}','{5}','{6}','{7}','{8}')".format(ANO,PIN,amo,NOC,Card,Cno,CVV,expdt,through)
        cur.execute(query1)
        mycon.commit()
        query = 'UPDATE accinfo SET balance = balance + %s WHERE accountno = %s'
        params = (amo, ANO)
        cur.execute(query, params)
        mycon.commit()
        mycon.close()



class DepositDD(QDialog):
    def __init__(self):
        super(DepositDD,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\depositdd.ui",self)
        self.tim_2.setMaximum(1000000000)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.ba21.clicked.connect(self.gotodeposit)
        self.seek.clicked.connect(self.depositing)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotodeposit(self):
        deposit=DepositPage()
        widget.addWidget(deposit)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def depositing(self):
        ANO=self.fir.text()
        PIN=self.las.text()
        amo=self.tim_2.value()
        NOC=self.Pno_3.text()
        Card=self.typ.currentText()
        Cno=self.Pno.text()
        CVV=self.Pno_2.text()
        expdt=self.Pno_4.text()
        through='Debit Card'
     
        if len(ANO)==0 or len(PIN)==0 or amo==0 or len(NOC)==0 or len(Card)==0 or len(Cno)==0 or len(CVV)==0 or len(expdt)==0:
            self.errorA.setText("Please fill all the fields!")
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        depositcd=[ANO,PIN,amo,NOC,Card,Cno,CVV,expdt,through]
        query1="INSERT INTO deposit VALUES ('{0}','{1}',{2},'{3}','{4}','{5}','{6}','{7}','{8}')".format(ANO,PIN,amo,NOC,Card,Cno,CVV,expdt,through)
        cur.execute(query1)
        mycon.commit()
        query = 'UPDATE accinfo SET balance = balance + %s WHERE accountno = %s'
        params = (amo, ANO)
        cur.execute(query, params)
        mycon.commit()
        mycon.close()



class TransferPage(QDialog):
    def __init__(self):
        super(TransferPage,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\transferm.ui",self)
        self.ba20.clicked.connect(self.gotoaccounts)
        self.nri.clicked.connect(self.gotonri)
        self.buzz.clicked.connect(self.gotobuzz)
        self.agri.clicked.connect(self.gotoagripage)
        self.about.clicked.connect(self.gotoaboutus)
        self.logout.clicked.connect(self.gotologin)
        self.tm.clicked.connect(self.transfermon)
        self.mgt.clicked.connect(self.gotomang)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 125236.png")
        self.label_2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 125808.png")
        self.label_3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)
   

    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotointernational(self):
        inter=InternationalPage()
        widget.addWidget(inter)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1)   


    def gotocards(self):
        card=CardPage()
        widget.addWidget(card)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoaboutus(self):
        aboutus=AboutUsPage()
        widget.addWidget(aboutus)
        widget.setCurrentIndex(widget.currentIndex()+1)

       
    def gotoaccounts(self):
        accounts=AccountPage()
        widget.addWidget(accounts)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def transfermon(self):
        tmon=TransferMoney()
        widget.addWidget(tmon)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotomang(self):
        mag=ManageT()
        widget.addWidget(mag)
        widget.setCurrentIndex(widget.currentIndex()+1)



class ManageT(QDialog):
    def __init__(self):
        super(ManageT,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\entert.ui",self)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)
        self.ba12.clicked.connect(self.gototransferpage)
        self.openac.clicked.connect(self.entering)


    def gototransferpage(self):
        transferpage=TransferPage()
        widget.addWidget(transferpage)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def entering(self):
        tid=self.accname.text()

        if len(tid)==0:
            self.errorA.setText("Please enter all the fields!")

        else:
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            enter=[tid]
            query='SELECT tid from transfer WHERE tid=%s'
            params=(tid,)
            cur.execute(query,params)
            result=cur.fetchone()[0]
            mycon.close()

            if str(result)!=tid:
                self.errorA.setText("Invalid Transfer ID!")

            else:
                tdet=TD(tid)
                widget.addWidget(tdet)
                widget.setCurrentIndex(widget.currentIndex()+1)



class TD(QDialog):
    def __init__(self,tid):
        super(TD,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\td.ui",self)
        self.deluse.clicked.connect(self.gototransferpage)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM transfer WHERE TID = %s'
        params=(tid,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A_2.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(result[5])
        self.D.setText(result[6])
        self.E.setText(result[7])
        self.F.setText(result[9])
        self.G.setText(str(result[3]))
        self.H.setText(str(result[10]))


    def gototransferpage(self):
        transferpage=TransferPage()
        widget.addWidget(transferpage)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotodeluse(self,tid):
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='DELETE FROM transfer WHERE tid = %s'
        params=(tid,)
        cur.execute(query,params)
        mycon.commit()
        mycon.close()
       
        delaT=DeletedT()
        widget.addWidget(delaT)
        widget.setCurrentIndex(widget.currentIndex()+1)



class DeletedT(QDialog):
    def _init__(self):
        super(DeletedT,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\tcancel.ui",self)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.gb.clicked.connect(self.gototransferpage)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gototransferpage(self):
        transferpage=TransferPage()
        widget.addWidget(transferpage)
        widget.setCurrentIndex(widget.currentIndex()+1)



class TransferMoney(QDialog):
    def __init__(self):
        super(TransferMoney,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\transfer.ui",self)
        self.tim_2.setMaximum(100000000)
        self.ba21.clicked.connect(self.gototransferpage)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.seek.clicked.connect(self.transferring)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)

    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gototransferpage(self):
        transferpage=TransferPage()
        widget.addWidget(transferpage)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def transferring(self):
        SN=self.fir.text()
        SAN=self.fir_2.text()
        SPIN=self.las.text()
        amo=self.tim_2.value()
        pup=self.las_4.text()
        BN=self.Pno.text()
        BAN=self.Pno_2.text()
        BKN=self.las_2.text()
        BI=self.las_3.text()
        ttype=self.typ_2.currentText()
        tid=random.randint(10**5,(10**6)-1)
        
        if len(SN)==0 or len(SAN)==0 or len(SPIN)==0 or amo==0 or len(pup)==0 or len(BN)==0 or len(BAN)==0 or len(BKN)==0 or len(BI)==0:
            self.errorA.setText("Please fill all the fields!")
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()

        query0="SELECT IFSC from accreposit where AccountNo = %s"
        params=(BAN,)
        cur.execute(query0,params)
        result=cur.fetchone()[0]
        if(result!=BI):
            self.errorA.setText("Beneficier Account cannot be validated!")

        query1="INSERT INTO transfer VALUES ('{0}','{1}','{2}',{3},'{4}','{5}','{6}','{7}','{8}','{9}',{10})".format(SN,SAN,SPIN,amo,pup,BN,BAN,BKN,BI,ttype,tid)
        cur.execute(query1)
        mycon.commit()

        query = 'UPDATE accinfo SET balance = balance - %s WHERE accountno = %s'
        params = (amo, SAN)
        cur.execute(query, params)
        mycon.commit()
        mycon.close()

        tid=TID(tid)
        widget.addWidget(tid)
        widget.setCurrentIndex(widget.currentIndex()+1)



class Wait(QDialog):
    def __init__(self):
        super(Wait,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\wait.ui",self)
        self.deluse.clicked.connect(self.transfermon)
        qpixmap1 = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-22 202710.png")
        self.label_2.setPixmap(qpixmap1)


    def transfermon(self):
        tmon=TransferMoney()
        widget.addWidget(tmon)
        widget.setCurrentIndex(widget.currentIndex()+1)



class TID(QDialog):
    def __init__(self,tid):
        super(TID,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\td.ui",self)
        self.deluse.clicked.connect(self.transfermon)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM transfer WHERE tid = %s'
        params=(tid,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A_2.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(result[5])
        self.D.setText(result[6])
        self.E.setText(result[7])
        self.F.setText(result[9])
        self.G.setText(str(result[3]))
        self.H.setText(str(result[10]))


    def gotobankmain(self):
        bmain=BankMainPage()
        widget.addWidget(bmain)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobank(self):
        BankAcc=AccountCreate()
        widget.addWidget(BankAcc)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def transfermon(self):
        tmon=TransferMoney()
        widget.addWidget(tmon)
        widget.setCurrentIndex(widget.currentIndex()+1)



class OpenAccount(QDialog):
    def __init__(self):
        super(OpenAccount,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\openaccount.ui",self)
        self.samt.setMaximum(100000000)
        self.samt.setMinimum(5000)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.openac.clicked.connect(self.gotoaccountopen)
        self.ba12.clicked.connect(self.gotoaccounts)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)



    def gotosetm1(self):
        self.errorA.setText("Cannot switch menu now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoaccounts(self):
        accounts=AccountPage()
        widget.addWidget(accounts)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoaccountopen(self):
        AName=self.accname.text()
        AName2=self.accname2.text()
        Atype=self.comboBox.currentText()
        ANumber=random.randint(10**11, (10**12)-1)
        PANnumber=self.pan.text()
        Nominee=self.nom.text()
        StartingAmount=self.samt.value()
        PIN=random.randint(10**3, (10**4)-1)
        city=self.city.text()
        Zip=self.zip.text()
        stat='pending'
        username="a"
        passw="b"

        if len(AName)==0 or len(PANnumber)==0 or StartingAmount==0 or len(city)==0 or len(Zip)==0:
            self.errorA.setText("Please enter all inputs")

        else:
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            accountess=[ANumber,PIN]
            query="INSERT INTO accounts VALUES ('{0}','{1}')".format(ANumber,PIN)
            cur.execute(query)
            mycon.commit()
            
            Accountinfo=[AName,AName2,Nominee,Atype,PANnumber,StartingAmount,ANumber,PIN,city,Zip,stat,username,passw]
            query="INSERT INTO accinfo VALUES('{0}','{1}','{2}','{3}','{4}',{5},'{6}','{7}','{8}','{9}','{10}','{11}','{12}')".format(AName,AName2,Nominee,Atype,PANnumber,StartingAmount,ANumber,PIN,city,Zip,stat,username,passw)
            cur.execute(query)
            mycon.commit()
            mycon.close

            rs=ReqSub()
            widget.addWidget(rs)
            widget.setCurrentIndex(widget.currentIndex()+1)



class CardPage(QDialog):
    def __init__(self):
        super(CardPage,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\cards.ui",self)
        self.ba12.clicked.connect(self.gotopersonal)
        self.personal.clicked.connect(self.gotopersonal)
        self.buzz.clicked.connect(self.gotobuzz)
        self.agri.clicked.connect(self.gotoagripage)
        self.about.clicked.connect(self.gotoaboutus)
        self.logout.clicked.connect(self.gotologin)
        self.rcd.clicked.connect(self.gotoreqcd)
        self.mcd.clicked.connect(self.gotomcd)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 115505.png")
        self.label_3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 120122.png")
        self.label_5.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotopersonal(self):
        personal=PersonalPage()
        widget.addWidget(personal)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotointernational(self):
        inter=InternationalPage()
        widget.addWidget(inter)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1)    


    def gotoaboutus(self):
        aboutus=AboutUsPage()
        widget.addWidget(aboutus)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoreqcd(self):
        reqcd=RequestCD()
        widget.addWidget(reqcd)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotomcd(self):
        mancd=ManCd()
        widget.addWidget(mancd)
        widget.setCurrentIndex(widget.currentIndex()+1)



class ManCd(QDialog):
    def __init__(self):
        super(ManCd,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\entercd.ui",self)
        self.ba12.clicked.connect(self.gotocards)
        self.openac.clicked.connect(self.gotocd)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotocards(self):
        card=CardPage()
        widget.addWidget(card)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotocd(self):
        code=self.ckd.text()

        if len(code)==0:
            self.errorA.setText("Please fill all the fields!")
        else:
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            query='SELECT status FROM dbcard WHERE ckd = %s'
            params=(code,)
            cur.execute(query,params)
            result=cur.fetchone()

            if result==None:
                self.errorA.setText("Invalid Card Number or CVV!")

            else:
                if result=='pending':
                    approveddp=DBApproved()
                    widget.addWidget(approveddp)
                    widget.setCurrentIndex(widget.currentIndex()+1)
                else:

                    cdet=CardD(code)
                    widget.addWidget(cdet)
                    widget.setCurrentIndex(widget.currentIndex()+1)



class CardD(QDialog):
    def __init__(self,code):
        super(CardD,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\ccd.ui",self)
        self.deluse.clicked.connect(self.gotomcd)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM dbcard WHERE ckd = %s'
        params=(code,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C.setText(result[2])
        self.F.setText(str(result[5]))
        self.G.setText(str(result[7]))
        self.H.setText(str(result[6]))


    def gotomcd(self):
        mancd=ManCd()
        widget.addWidget(mancd)
        widget.setCurrentIndex(widget.currentIndex()+1)



class CancelCard(QDialog):
    def __init__(self):
        super(CancelCard,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\cancelcard.ui",self)  
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.ba26.clicked.connect(self.gotocards)
        self.logout.clicked.connect(self.gotologin)
        self.req.clicked.connect(self.cancelling)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)
       

    def gotosetm1(self):
        self.errorC.setText("Cannot switch menu now!")
        

    def gotocards(self):
        card=CardPage()
        widget.addWidget(card)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def cancelling(self):
        ckd=self.ckd.text()
        type=self.typ.currenText()

        if len(ckd)==0:
            self.errorC.setText("Please fill all the fields!")
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()

        if type=='Credit Card':
            query='DELETE FROM cdcard WHERE keycode=\''+ckd+"\'"
            cur.execute(query)
            mycon.commit()
            mycon.close()

        else:
            query='DELETE FROM dbcard WHERE ckd=\''+ckd+"\'"
            cur.execute(query)
            mycon.commit()
            mycon.close()
        
        approveddp=DBCancelled()
        widget.addWidget(approveddp)
        widget.setCurrentIndex(widget.currentIndex()+1)



class DBCancelled(QDialog):
    def __init__(self):
        super(DBCancelled,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\cancelledcard.ui",self)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.gb.clicked.connect(self.gotocards)
        self.logout.clicked.connect(self.gotologin)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotosetm1(self):
        self.errorC.setText("Cannot switch menu now!")


    def gotocards(self):
        card=CardPage()
        widget.addWidget(card)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)



class RequestDB(QDialog):
    def __init__(self):
        super(RequestDB,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\reqdbcard.ui",self)
        self.tim.setMinimum(1)
        self.tim_2.setMaximum(1000000000)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.ba24.clicked.connect(self.gotocards)
        self.logout.clicked.connect(self.gotologin)
        self.req.clicked.connect(self.gotocardissue)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotosetm1(self):
        self.errorC.setText("Cannot switch menu now!")


    def gotocards(self):
        card=CardPage()
        widget.addWidget(card)
        widget.setCurrentIndex(widget.currentIndex()+1)
  

    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotocardissue(self):
        FN=self.fir.text()
        LN=self.las.text()
        PN=self.Pno.text()
        VAL=self.tim.value()
        Zip=self.zip.text()
        lim=self.tim_2.value()
        typec=self.typ.currentText()
        CVV=random.randint(100, 999)
        Cno=random.randint(10000, 99999)
        ckd=self.ckd.text()
        ano=self.acno.text()
        pin=self.pin.text()

        if len(FN)==0 or len(LN)==0 or len(PN)==0 or VAL==0 or len(Zip)==0 or len(ckd)==0 or len(ano)==0 or len(pin)==0 or lim==0:
            self.errorC.setText("Please fill all the fields!")
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        ploan=[FN,LN,PN,VAL,Zip,lim,CVV,Cno,typec,ckd,ano,pin]
        query="INSERT INTO dbcard VALUES ('{0}','{1}','{2}',{3},'{4}',{5},{6},{7},'{8}','{9}','{10}','{11}')".format(FN,LN,PN,VAL,Zip,lim,CVV,Cno,typec,ckd,ano,pin)
        cur.execute(query)
        mycon.commit()
        mycon.close()

        approveddp=DBApproved()
        widget.addWidget(approveddp)
        widget.setCurrentIndex(widget.currentIndex()+1)



class DBApproved(QDialog):
    def __init__(self):
        super(DBApproved,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\approveddp.ui",self)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.gb.clicked.connect(self.gotocards)
        self.logout.clicked.connect(self.gotologin)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotosetm1(self):
        self.errorC.setText("Cannot switch menu now!")


    def gotocards(self):
        card=CardPage()
        widget.addWidget(card)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)



class RequestCD(QDialog):
    def __init__(self):
        super(RequestCD,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\reqcdcard.ui",self)
        self.tim_2.setMaximum(1000000000)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.ba25.clicked.connect(self.gotocards)
        self.logout.clicked.connect(self.gotologin)
        self.req.clicked.connect(self.gotocardissue)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotosetm1(self):
        self.errorD.setText("Cannot switch menu now!")


    def gotocards(self):
        card=CardPage()
        widget.addWidget(card)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)
   

    def gotocardissue(self):
        FN=self.fir.text()
        LN=self.las.text()
        PN=self.Pno.text()
        VAL=3
        Zip=self.zip.text()
        lim=self.tim_2.value()
        typec=self.typ.currentText()
        CVV = random.randint(100, 999)
        while CVV % 111 == 0 or CVV % 100 == CVV % 10 or (CVV // 10) % 11 == 0:
            CVV = random.randint(100, 999)
        current_date=datetime.date.today()
        date_string = current_date.strftime("%Y-%m-%d")
        self.label_3.setText('2023-06-20')
        Cno=random.randint(10000, 99999)
        ckd=self.ckd.text()
        ano=self.acno.text()
        pin=self.pin.text()
        tyl = current_date + datetime.timedelta(days=3*365)
        stat='pending'

        if len(FN)==0 or len(LN)==0 or len(PN)==0 or VAL==0 or len(Zip)==0 or lim==0 or len(ckd)==0 or len(ano)==0 or len(pin)==0:
            self.errorD.setText("Please fill all the fields!")
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()

        credit=[FN,LN,PN,VAL,Zip,lim,CVV,Cno,typec,ckd,ano,pin,current_date]
        query="INSERT INTO dbcard VALUES ('{0}','{1}','{2}',{3},'{4}',{5},{6},{7},'{8}','{9}','{10}','{11}','{12}')".format(FN,LN,PN,VAL,Zip,lim,CVV,Cno,typec,ckd,ano,pin,stat)
        cur.execute(query)
        mycon.commit()
        mycon.close()

        approveddp=DBApproved()
        widget.addWidget(approveddp)
        widget.setCurrentIndex(widget.currentIndex()+1)



class DBApproved(QDialog):
    def __init__(self):
        super(DBApproved,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\approveddp.ui",self)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.gb.clicked.connect(self.gotocards)
        self.logout.clicked.connect(self.gotologin)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotosetm1(self):
        self.errorC.setText("Cannot switch menu now!")


    def gotocards(self):
        card=CardPage()
        widget.addWidget(card)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)



class PersonalLoans(QDialog):
    def __init__(self):
        super(PersonalLoans,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\ploans.ui",self)
        self.ba20.clicked.connect(self.gotoBankMain)
        self.nri.clicked.connect(self.gotonri)
        self.buzz.clicked.connect(self.gotobuzz)
        self.agri.clicked.connect(self.gotoagripage)
        self.about.clicked.connect(self.gotoaboutus)
        self.logout.clicked.connect(self.gotologin)
        self.loans.clicked.connect(self.gotoperloans)
        self.seekl.clicked.connect(self.gotorates)
        self.loans.clicked.connect(self.gotovl)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 123143.png")
        self.label_2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-13 123619.png")
        self.label_3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoBankMain(self):
        personal=PersonalPage()
        widget.addWidget(personal)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotointernational(self):
        inter=InternationalPage()
        widget.addWidget(inter)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1)  


    def gotoaboutus(self):
        aboutus=AboutUsPage()
        widget.addWidget(aboutus)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)

        
    def gotoperloans(self):
        perloans=PersonalLoans()
        widget.addWidget(perloans)
        widget.setCurrentIndex(widget.currentIndex()+1) 


    def gotorates(self):
        rates=InterestRates()
        widget.addWidget(rates)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotovl(self):
        vl=ViewLoan()
        widget.addWidget(vl)
        widget.setCurrentIndex(widget.currentIndex()+1)



class ViewLoan(QDialog):
    def __init__(self):
        super(ViewLoan,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\enterpl.ui",self)
        self.ba12.clicked.connect(self.gotoperloans)
        self.openac.clicked.connect(self.gotolv)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotoperloans(self):
        perloans=PersonalLoans()
        widget.addWidget(perloans)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotolv(self):
        LPass=self.lid.text()
        
        if LPass==0:
         self.errorA.setText("Please fill all the fields!")   
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT status FROM ploan WHERE GPNo = %s'
        params=(LPass,)
        cur.execute(query,params)
        result=cur.fetchone()[0] 

        if result!='pending':
            approved1=PlApproved1(LPass)
            widget.addWidget(approved1)
            widget.setCurrentIndex(widget.currentIndex()+1)
        
        else:
            approved=PlApproved(LPass)
            widget.addWidget(approved)
            widget.setCurrentIndex(widget.currentIndex()+1)



class PlApproved1(QDialog):
    def __init__(self,LPass):
        super(PlApproved1,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\approvedpl1.ui",self)
        self.gb.clicked.connect(self.gotoploans)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM ploan WHERE GPNo = %s'
        params=(LPass,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C_2.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(result[4])
        self.F.setText(str(result[6]))
        self.G.setText(str(result[7]))
        self.H.setText(str(result[10]))
        self.I.setText(str(result[9]))
        self.J.setText(str(result[11]))
        self.J_2.setText(str(result[12]))
      
        
    def gotoploans(self):
        perloans=PersonalLoans()
        widget.addWidget(perloans)
        widget.setCurrentIndex(widget.currentIndex()+1)



class InterestRates(QDialog):
    def __init__(self):
        super(InterestRates,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\intrates.ui",self)
        self.ba22.clicked.connect(self.gotoploans)
        self.nri.clicked.connect(self.gotonri)
        self.buzz.clicked.connect(self.gotobuzz)
        self.agri.clicked.connect(self.gotoagripage)
        self.about.clicked.connect(self.gotoaboutus)
        self.logout.clicked.connect(self.gotologin)
        self.cont.clicked.connect(self.gotoseekloan)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)
   

    def gotonri(self):
        nri=NRIPage()
        widget.addWidget(nri)
        widget.setCurrentIndex(widget.currentIndex()+1)
   

    def gotobuzz(self):
        buzz=BusinessPage()
        widget.addWidget(buzz)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotointernational(self):
        inter=InternationalPage()
        widget.addWidget(inter)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoagripage(self):
        agri=AgriPage()
        widget.addWidget(agri)
        widget.setCurrentIndex(widget.currentIndex()+1)   


    def gotoaboutus(self):
        aboutus=AboutUsPage()
        widget.addWidget(aboutus)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoploans(self):
        perloans=PersonalLoans()
        widget.addWidget(perloans)
        widget.setCurrentIndex(widget.currentIndex()+1) 


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotoseekloan(self):
        seekloan=SeekLoan()
        widget.addWidget(seekloan)
        widget.setCurrentIndex(widget.currentIndex()+1)



class SeekLoan(QDialog):
    def __init__(self):
        super(SeekLoan,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\seekloan.ui",self)
        self.tim_2.setMinimum(100000)
        self.tim_2.setMaximum(1000000000)
        self.ba21.clicked.connect(self.gotointrates)
        self.personal.clicked.connect(self.gotosetm1)
        self.nri.clicked.connect(self.gotosetm1)
        self.buzz.clicked.connect(self.gotosetm1)
        self.agri.clicked.connect(self.gotosetm1)
        self.about.clicked.connect(self.gotosetm1)
        self.logout.clicked.connect(self.gotologin)
        self.seek.clicked.connect(self.loanaccept)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101045.png")
        self.l2.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 101441.png")
        self.l3.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-21 095325.png")
        self.l4.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102133.png")
        self.l9.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 102803.png")
        self.l10.setPixmap(qpixmap)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-14 103610.png")
        self.l1.setPixmap(qpixmap)


    def gotointrates(self):
        rates=InterestRates()
        widget.addWidget(rates)
        widget.setCurrentIndex(widget.currentIndex()+1)

    
    def gotosetm1(self):
        self.errorA.setText("Cannot switch options now!")


    def gotologin(self):
        login=LoginScreen()
        widget.addWidget(login)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def loanaccept(self):
        FN=self.fir.text()
        LN=self.las.text()
        ltype=self.typ.currentText()
        PNo=self.Pno.text()
        GPNo=self.Pno_3.text()
        GN=self.gna.text()
        dur=self.tim.value()
        pamo=self.tim_2.value()
        Rate=0
        SI=0
        damo=0
        Ano=self.lid.text()
        APIN=self.lkey.text()
        LID=random.randint(100000, 999999)
        lpass=random.randint(1000,9999)
        stat='pending'

        if len(FN)==0 or len(LN)==0 or len(ltype)==0 or len(PNo)==0 or len(GPNo)==0 or len(GN)==0 or dur==0 or pamo==0:
            self.errorA.setText("Please fill all the fields!")

        if ltype=='Personal Loan':
            Rate=10
            SI=(pamo*10*dur)/100
            damo=pamo+SI
            
        elif ltype=='Auto Loan':
            Rate=5
            SI=(pamo*5*dur)/100
            damo=pamo+SI

        elif ltype=='Housing Loan':
            Rate=4
            SI=(pamo*4*dur)/100
            damo=pamo+SI

        else:
            Rate=6
            SI=(pamo*6*dur)/100    
            damo=pamo+SI

        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        ploan=[FN,LN,ltype,PNo,GN,GPNo,dur,pamo,SI,damo,Rate,Ano,APIN,LID,lpass]
        query="INSERT INTO ploan VALUES ('{0}','{1}','{2}','{3}','{4}','{5}',{6},{7},{8},{9},{10},{11},{12},'{13}','{14}','{15}')".format(FN,LN,ltype,PNo,GN,GPNo,dur,pamo,SI,damo,Rate,LID,lpass,Ano,APIN,stat)
        cur.execute(query)
        mycon.commit()
        query = 'UPDATE accinfo SET balance = balance + %s WHERE accountno = %s'
        params = (pamo, Ano)
        cur.execute(query, params)
        mycon.commit()
        mycon.close()

        approved=PlApproved(LID)
        widget.addWidget(approved)
        widget.setCurrentIndex(widget.currentIndex()+1)



class PlApproved(QDialog):
    def __init__(self,LID):
        super(PlApproved,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\approvedpl.ui",self)
        self.gb.clicked.connect(self.gotoploans)
        qpixmap1 = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-17 192235.png")
        self.label_2.setPixmap(qpixmap1)

        
    def gotoploans(self):
        perloans=PersonalLoans()
        widget.addWidget(perloans)
        widget.setCurrentIndex(widget.currentIndex()+1)



class CreateAccScreen(QDialog):
    def __init__(self):
        super(CreateAccScreen, self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\Register.ui",self)
        self.password1.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
        self.password2.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
        self.signup.clicked.connect(self.signupfunction)
        self.ba9.clicked.connect(self.gotowelcomescreen)
        qpixmap = QPixmap(r"C:\Users\91887\Pictures\Screenshots\Screenshot 2023-05-15 184416.png")
        self.label_4.setPixmap(qpixmap)


    def gotowelcomescreen(self):
        welcomescreen=WelcomeScreen()
        widget.addWidget(welcomescreen)
        widget.setCurrentIndex(widget.currentIndex()+1)
        

    def signupfunction(self):
        user = self.username1.text()
        password=self.password1.text()
        confirmpassword=self.password2.text()

        if len(user)==0 or len(password)==0 or len(confirmpassword)==0:
            self.error1.setText("Please fill in all inputs")

        elif password!=confirmpassword:
            self.error1.setText("Passwords do not match")

        else:
            mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
            cur=mycon.cursor()
            user_info = [user, password]
            query="INSERT INTO EssDetails (username, password) VALUES ('{0}','{1}')".format(user,password)
            cur.execute(query)
            mycon.commit()
            mycon.close()

            fillprofile= FillProfileScreen()
            widget.addWidget(fillprofile)
            widget.setCurrentIndex(widget.currentIndex()+1)



class FillProfileScreen(QDialog):
    def __init__(self):
        super(FillProfileScreen,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\fillprofile.ui",self)
        self.signup1.clicked.connect(self.signup1function)
        self.ba8.clicked.connect(self.gotoregister)


    def gotoregister(self):
        create=CreateAccScreen()
        widget.addWidget(create)
        widget.setCurrentIndex(widget.currentIndex()+1)
  

    def signup1function(self):
        Fn=self.Fname.text()
        Ln=self.Lname.text()
        Phone=self.Pno.text()
        Gender=self.Gender.currentText()
        DOB=self.dateofbir.text()
        Email=self.eid.text()
        Age=self.Age.value()
        Occup=self.occu.text()
        Aadh=self.Aadid.text()
        City=self.city.text()

        if len(Fn)==0 or len(Phone)==0 or len(DOB)==0 or len(Email)==0 or len(Occup)==0 or len(Aadh)==0 or len(City)==0:
            self.error2.setText("Please fill in all inputs")

        elif len(Phone)!=10:
            self.error2.setText("Invalid Phone Number")

        else:
             mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
             cur=mycon.cursor()
             
             profile= [Fn, Ln, Phone, Gender, DOB, Email, Age, Occup, Aadh, City]
             query="INSERT INTO profile values ('{0}','{1}',{2},'{3}','{4}','{5}',{6},'{7}',{8},'{9}')".format(Fn,Ln,Phone,Gender,DOB,Email,Age,Occup,Aadh,City)
             cur.execute(query)
             mycon.commit()
             mycon.close()
             pd=ProfileDetails(Aadh)
             widget.addWidget(pd)
             widget.setCurrentIndex(widget.currentIndex()+1)



class ProfileDetails(QDialog):
    def __init__(self,Aadh):
        super(ProfileDetails,self).__init__()
        loadUi(r"C:\Users\91887\Documents\Stark Bank\pd.ui",self)
        self.ba1.clicked.connect(self.gotofp)
        self.deluse.clicked.connect(self.gotobank)
        mycon=mys.connect(host='localhost',user='root',password='7631',database='starkbankdb', auth_plugin='mysql_native_password')
        cur=mycon.cursor()
        query='SELECT * FROM profile WHERE Aadhar = %s'
        params=(Aadh,)
        cur.execute(query,params)
        result=cur.fetchone()
        self.A.setText(result[0])
        self.B.setText(result[1])
        self.C_2.setText(result[2])
        self.D.setText(result[3])
        self.E.setText(result[4])
        self.F.setText(result[5])
        self.G.setText(str(result[6]))
        self.H.setText(result[7])
        self.I.setText(str(result[8]))
        self.J.setText(result[9])


    def gotofp(self):
        fillprofile= FillProfileScreen()
        widget.addWidget(fillprofile)
        widget.setCurrentIndex(widget.currentIndex()+1)


    def gotobank(self):
        BankAcc=AccountCreate()
        widget.addWidget(BankAcc)
        widget.setCurrentIndex(widget.currentIndex()+1)





#main
app=QApplication(sys.argv)
welcome=WelcomeScreen()
widget=QtWidgets.QStackedWidget()
widget.addWidget(welcome)
widget.setFixedWidth(978)
widget.setFixedHeight(674)
widget.show()
app.exec()
