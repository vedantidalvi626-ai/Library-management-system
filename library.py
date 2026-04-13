from tkinter import*
import mysql.connector
from tkinter import messagebox
import tkinter
import datetime

#ui
class LibraryManagementSystem:
    def __init__(self,root):
        self.root=root
        self.root.title("LIBRARY MANAGEMENT SYSTEM")
        self.root.geometry("1550x800+0+0")

        #variable

        self.member_var = StringVar()
        self.prn_var = StringVar()
        self.id_var = StringVar()
        self.firstname_var = StringVar()
        self.lastname_var = StringVar()
        self.address1_var = StringVar()
        self.address2_var = StringVar()
        self.postcode_var = StringVar()
        self.mobile_var = StringVar()
        self.bookid_var = StringVar()
        self.booktitle_var = StringVar()
        self.author_var = StringVar()
        self.dateborrowed_var = StringVar()
        self.datedue_var = StringVar()
        self.daysonbook_var = StringVar()
        self.latereturnfine_var = StringVar()
        self.dateoverdue_var = StringVar()
        self.finalprice_var = StringVar()

        lbltitle=Label(self.root,text="LIBRARY MANAGEMENT SYSTEM",bg="powder blue",fg="green",bd=20,relief=RIDGE,font=("times new roman",50,"bold"),padx=2,pady=6)
        lbltitle.pack(side=TOP,fill=X)

        frame=Frame(self.root,bd=12,relief=RIDGE,padx=20,bg="powder blue")
        frame.place(x=0,y=130,width=1530,height=450)

        dataframeleft=LabelFrame(frame,text="LIBRARY MEMBER INFORMATION",bg="powder blue",fg="green",bd=12,relief=RIDGE,font=("times new roman",12,"bold"))
        dataframeleft.place(x=0,y=3,width=900,height=450)

        lblmember=Label(dataframeleft,bg="powder blue",text="MEMBER TYPE:",font=("times new roman",15,"bold"),padx=2,pady=6)
        lblmember.grid(row=0,column=0,sticky=W)
        from tkinter import ttk
        commember=ttk.Combobox(dataframeleft,font=("times new roman",12,"bold"),textvariable=self.member_var,width=27,state="readonly")
        commember["value"]=("Admin Staff","student","lecturer")
        commember.grid(row=0,column=1)

        lblprn_no=Label(dataframeleft,bg="powder blue", text="PRN NO:", font=("times new roman", 15, "bold"),padx=2, pady=6)
        lblprn_no.grid(row=1,column=0,sticky=W)
        txtprn_no=Entry(dataframeleft,font=("times new roman",12,"bold"),textvariable=self.prn_var,width=29)
        txtprn_no.grid(row=1,column=1)

        lblid = Label(dataframeleft, bg="powder blue", text="ID:", font=("times new roman", 15, "bold"), padx=2,pady=6)
        lblid.grid(row=2, column=0, sticky=W)
        txtid = Entry(dataframeleft, font=("times new roman", 12, "bold"),textvariable=self.id_var, width=29)
        txtid.grid(row=2, column=1)

        lblfirstname= Label(dataframeleft, bg="powder blue", text="FIRST NAME:", font=("times new roman", 15, "bold"), padx=2,pady=6)
        lblfirstname.grid(row=3, column=0, sticky=W)
        txtfirstname = Entry(dataframeleft, font=("times new roman", 12, "bold"),textvariable=self.firstname_var, width=29)
        txtfirstname.grid(row=3, column=1)

        lbllastname = Label(dataframeleft, bg="powder blue", text="LAST NAME:", font=("times new roman", 15, "bold"),padx=2, pady=6)
        lbllastname.grid(row=4, column=0, sticky=W)
        txtlastname = Entry(dataframeleft, font=("times new roman", 12, "bold"),textvariable=self.lastname_var, width=29)
        txtlastname.grid(row=4, column=1)

        lbladdress1 = Label(dataframeleft, bg="powder blue", text="ADDRESS 1:", font=("times new roman", 15, "bold"),padx=2, pady=6)
        lbladdress1.grid(row=5, column=0, sticky=W)
        txtaddress1 = Entry(dataframeleft, font=("times new roman", 12, "bold"),textvariable=self.address1_var, width=29)
        txtaddress1.grid(row=5, column=1)

        lbladdress2= Label(dataframeleft, bg="powder blue", text="ADDRESS 2:", font=("times new roman", 15, "bold"),padx=2, pady=6)
        lbladdress2.grid(row=6, column=0, sticky=W)
        txtaddress2 = Entry(dataframeleft, font=("times new roman", 12, "bold"),textvariable=self.address2_var, width=29)
        txtaddress2.grid(row=6, column=1)

        lblpostcode = Label(dataframeleft, bg="powder blue", text="POSTCODE:", font=("times new roman", 15, "bold"),padx=2, pady=6)
        lblpostcode.grid(row=7, column=0, sticky=W)
        txtpostcode = Entry(dataframeleft, font=("times new roman", 12, "bold"),textvariable=self.postcode_var, width=29)
        txtpostcode.grid(row=7, column=1)

        lblmobile = Label(dataframeleft, bg="powder blue", text="MOBILE:", font=("times new roman", 15, "bold"), padx=2, pady=6)
        lblmobile.grid(row=8, column=0, sticky=W)
        txtmobile = Entry(dataframeleft, font=("times new roman", 12, "bold"),textvariable=self.mobile_var, width=29)
        txtmobile.grid(row=8, column=1)

        lblbookid = Label(dataframeleft, bg="powder blue", text="BOOK ID:", font=("times new roman", 15, "bold"),padx=2, pady=6)
        lblbookid.grid(row=0, column=2, sticky=W)
        txtbookid = Entry(dataframeleft, font=("times new roman", 12, "bold"),textvariable=self.bookid_var, width=29)
        txtbookid.grid(row=0, column=3)

        lblbooktitle = Label(dataframeleft, bg="powder blue", text="BOOK TITLE:", font=("times new roman", 15, "bold"),padx=2, pady=6)
        lblbooktitle.grid(row=1, column=2, sticky=W)
        txtbooktitle = Entry(dataframeleft, font=("times new roman", 12, "bold"),textvariable=self.booktitle_var,width=29)
        txtbooktitle.grid(row=1, column=3)

        lblauthor = Label(dataframeleft, bg="powder blue", text="AUTHOR:", font=("times new roman", 15, "bold"),padx=2, pady=6)
        lblauthor.grid(row=2, column=2, sticky=W)
        txtauthor = Entry(dataframeleft, font=("times new roman", 12, "bold"),textvariable=self.author_var,width=29)
        txtauthor.grid(row=2, column=3)

        lbldateborrowed = Label(dataframeleft, bg="powder blue", text="DATE BORROWED:", font=("times new roman", 15, "bold"),padx=2, pady=6)
        lbldateborrowed.grid(row=3, column=2, sticky=W)
        txtdateborrowed = Entry(dataframeleft, font=("times new roman", 12, "bold"),textvariable=self.dateborrowed_var, width=29)
        txtdateborrowed.grid(row=3, column=3)

        lbldatedue = Label(dataframeleft, bg="powder blue", text="DATE DUE:",font=("times new roman", 15, "bold"), padx=2, pady=6)
        lbldatedue.grid(row=4, column=2, sticky=W)
        txtdatedue = Entry(dataframeleft, font=("times new roman", 12, "bold"),textvariable=self.datedue_var, width=29)
        txtdatedue.grid(row=4, column=3)

        lbldaysonbook = Label(dataframeleft, bg="powder blue", text="DAYS ON BOOK:",font=("times new roman", 15, "bold"), padx=2, pady=6)
        lbldaysonbook.grid(row=5, column=2, sticky=W)
        txtdaysonbook = Entry(dataframeleft, font=("times new roman", 12, "bold"),textvariable=self.daysonbook_var, width=29)
        txtdaysonbook.grid(row=5, column=3)

        lbllatereturnfine= Label(dataframeleft, bg="powder blue", text="LATE RETURN FINE:",font=("times new roman", 15, "bold"), padx=2, pady=6)
        lbllatereturnfine.grid(row=6, column=2, sticky=W)
        txtlatereturnfine = Entry(dataframeleft, font=("times new roman", 12, "bold"),textvariable=self.latereturnfine_var, width=29)
        txtlatereturnfine.grid(row=6, column=3)

        lbldateoverdue = Label(dataframeleft, bg="powder blue", text="DATE OVER DUE:",font=("times new roman", 15, "bold"), padx=2, pady=6)
        lbldateoverdue.grid(row=7, column=2, sticky=W)
        txtdateoverdue = Entry(dataframeleft, font=("times new roman", 12, "bold"),textvariable=self.dateoverdue_var, width=29)
        txtdateoverdue.grid(row=7, column=3)

        lblfinalprice = Label(dataframeleft, bg="powder blue", text="ACTUAL PRICE:",font=("times new roman", 15, "bold"), padx=2, pady=6)
        lblfinalprice.grid(row=8, column=2, sticky=W)
        txtfinalprice = Entry(dataframeleft, font=("times new roman", 12, "bold"),textvariable=self.finalprice_var, width=29)
        txtfinalprice.grid(row=8, column=3)

        dataframeright=LabelFrame(frame,text="BOOK DETAILS", bg="powder blue",fg="green",bd=12, relief=RIDGE, font=("times new roman", 12, "bold"),padx=2,pady=6)
        dataframeright.place(x=910,y=5,width=540,height=450)

        self.txtbox=Text(dataframeright,font=("times new roman", 12, "bold"),width=32,height=16,padx=2,pady=6)
        self.txtbox.grid(row=0,column=2)

        listscrollbar=Scrollbar(dataframeright)
        listscrollbar.grid(row=0,column=1,sticky="ns")

        listboooks=['Head Firt Book','Learn Python The Hard Way','Python Programming',"Secret Rashy",'Python Cookbook','Into The Machinelearning','Fluent Python'
                 'Machine Techno','My Python','Joss Elof Guru','Elite jungle python','Jungli python','Mumbai python','pune python','Machine python','Advance python','Inton python','Ishq python']

        def SelectBook(event=""):
            value=str(listbox.get(listbox.curselection()))
            x=value
            if(x=="Head Firt Book"):
                self.bookid_var.set("BXID5454")
                self.booktitle_var.set("Python Manual")
                self.author_var.set("Paul Berry")

                d1=datetime.date.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.50")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("RS.788")


            elif (x=="Learn Python The Hard Way"):
                self.bookid_var.set("BXID8796")
                self.booktitle_var.set("Basic Of Python")
                self.author_var.set("A SHAH")

                d1=datetime.date.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.90")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("RS.858")

            elif (x=="Python Programming"):
                self.bookid_var.set("BXID896")
                self.booktitle_var.set("Modules Of Python")
                self.author_var.set("ZED  SHAH")

                d1=datetime.date.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.20")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("RS.128")

            elif (x=="Secrete Rahshy"):
                self.bookid_var.set("BXID8796")
                self.booktitle_var.set("Basic Of Python")
                self.author_var.set("SHAH")

                d1=datetime.date.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.80")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("RS.988")

            elif (x=="Python Cook Book"):
                self.bookid_var.set("BXID8345")
                self.booktitle_var.set("Modules Of Python")
                self.author_var.set("Zva A SHAH")

                d1=datetime.date.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.90")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("RS.888")

            elif (x=="Into The Machine Learning"):
                self.bookid_var.set("BXID8798")
                self.booktitle_var.set("Basic Of Python")
                self.author_var.set("")

                d1=datetime.date.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.70")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("RS.888")

            elif (x=="Fluent PythonMachine Techno"):
                self.bookid_var.set("BXID8796")
                self.booktitle_var.set("Basic Of Python")
                self.author_var.set("ZED A SHAH")

                d1=datetime.date.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.70")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("RS.888")

            elif (x=="My Python"):
                self.bookid_var.set("BXID8796")
                self.booktitle_var.set("Basic Of Python")
                self.author_var.set("ZED A SHAH")
                d1=datetime.date.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.70")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("RS.888")


            elif (x=="Joss Elof Guru"):
                self.bookid_var.set("BXID8796")
                self.booktitle_var.set("Basic Of Python")
                self.author_var.set("ZED A SHAH")

                d1=datetime.date.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.70")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("RS.888")

            elif (x=="Elite Jungle Python"):
                self.bookid_var.set("BXID8796")
                self.booktitle_var.set("Basic Of Python")
                self.author_var.set("ZED A SHAH")

                d1=datetime.date.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.70")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("RS.888")

            elif (x=="Jungli Python"):
                self.bookid_var.set("BXID8796")
                self.booktitle_var.set("Basic Of Python")
                self.author_var.set("ZED A SHAH")

                d1=datetime.date.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.70")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("RS.888")

            elif (x=="Mumbai Python"):
                self.bookid_var.set("BXID8796")
                self.booktitle_var.set("Basic Of Python")
                self.author_var.set("ZED A SHAH")

                d1=datetime.date.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.70")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("RS.888")

            elif (x=="Pune Python"):
                self.bookid_var.set("BXID8796")
                self.booktitle_var.set("Basic Of Python")
                self.author_var.set("ZED A SHAH")

                d1=datetime.date.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.70")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("RS.888")

            elif (x=="Machine Python"):
                self.bookid_var.set("BXID8796")
                self.booktitle_var.set("Basic Of Python")
                self.author_var.set("ZED A SHAH")

                d1=datetime.date.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.70")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("RS.888")

            elif (x=="Advance Python"):
                self.bookid_var.set("BXID8796")
                self.booktitle_var.set("Basic Of Python")
                self.author_var.set("ZED A SHAH")

                d1=datetime.date.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.70")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("RS.888")

            elif (x=="Inton Python"):
                self.bookid_var.set("BXID8796")
                self.booktitle_var.set("Basic Of Python")
                self.author_var.set("ZED A SHAH")

                d1=datetime.date.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.70")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("RS.888")

            elif (x == "Ishq Python"):
                self.bookid_var.set("BXID8796")
                self.booktitle_var.set("Basic Of Python")
                self.author_var.set("ZED A SHAH")

        d1 = datetime.date.today()
        d2 = datetime.timedelta(days=15)
        d3 = d1 + d2
        self.dateborrowed_var.set(d1)
        self.datedue_var.set(d3)
        self.daysonbook_var.set(15)
        self.latereturnfine_var.set("Rs.70")
        self.dateoverdue_var.set("NO")
        self.finalprice_var.set("RS.888")





        listbox=Listbox(dataframeright,font=("times new roman", 12, "bold"),width=20,height=16)
        listbox.bind("<<ListboxSelect>>",SelectBook)
        listbox.grid(row=0,column=0,padx=4)
        listscrollbar.config(command=listbox.yview)

        for item in listboooks:
         listbox.insert(END,item)

        framebutton=Frame(self.root,bd=12,relief=RIDGE,padx=20,bg="powder blue")
        framebutton.place(x=0,y=530,width=1530,height=70)

        btnadddata=Button(framebutton,command=self.add_data,text="ADD DATA",font=("times new roman", 12, "bold"),width=23,bg="blue",fg="white")
        btnadddata.grid(row=0,column=0)

        btnadddata = Button(framebutton,command=self.ShowData ,text="SHOW DATA", font=("times new roman", 12, "bold"), width=23, bg="blue", fg="white")
        btnadddata.grid(row=0, column=1)

        btnadddata = Button(framebutton,command=self.update, text="UPDATE", font=("times new roman", 12, "bold"), width=23, bg="blue",fg="white")
        btnadddata.grid(row=0, column=2)

        btnadddata = Button(framebutton,command=self.delete,text="DELETE", font=("times new roman", 12, "bold"), width=23, bg="blue",fg="white")
        btnadddata.grid(row=0, column=3)

        btnadddata = Button(framebutton,command=self.reset ,text="RESET", font=("times new roman", 12, "bold"), width=23, bg="blue",fg="white")
        btnadddata.grid(row=0, column=4)

        btnadddata = Button(framebutton,command=self.iExit ,text="EXIT", font=("times new roman", 12, "bold"), width=23, bg="blue",fg="white")
        btnadddata.grid(row=0, column=5)



        framedetails=Frame(self.root,bd=12,relief=RIDGE,padx=20,bg="powder blue")
        framedetails.place(x=0,y=600,width=1530,height=195)

        table_frame=Frame(framedetails,bd=6,relief=RIDGE,padx=20,bg="powder blue")
        table_frame.place(x=0,y=2,width=1460,height=190)

        xscroll=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        yscroll=ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.Library_table=ttk.Treeview(table_frame,column=("membertype","prnno","id","firstname","lastname","address1",
        "address2","postid","mobile","bookid","booktitle","author","dateborrowed","datedue","days","latereturnfine","dateoverdue","finalprice"),xscrollcommand=xscroll.set,yscrollcommand=yscroll.set)

        xscroll.pack(side=BOTTOM,fill=X)
        yscroll.pack(side=RIGHT,fill=Y)

        xscroll.config(command=self.Library_table.xview)
        yscroll.config(command=self.Library_table.yview)

        self.Library_table.heading("membertype",text="Member Type")
        self.Library_table.heading("prnno",text="PRN NO")
        self.Library_table.heading("id",text="ID")
        self.Library_table.heading("firstname",text="First Name")
        self.Library_table.heading("lastname",text="Last Name")
        self.Library_table.heading("address1",text="Address 1")
        self.Library_table.heading("address2",text="Address 2")
        self.Library_table.heading("postid",text="Post Id")
        self.Library_table.heading("mobile",text="Mobile Number")
        self.Library_table.heading("bookid",text="Book Id")
        self.Library_table.heading("booktitle",text="Book Title")
        self.Library_table.heading("author",text="Author")
        self.Library_table.heading("dateborrowed",text="Date Borrowed")
        self.Library_table.heading("datedue",text="Date Due")
        self.Library_table.heading("days",text="Days On Book")
        self.Library_table.heading("latereturnfine",text="LateReturnFine")
        self.Library_table.heading("dateoverdue",text="DateOverDue")
        self.Library_table.heading("finalprice",text="FinalPrice")

        self.Library_table["show"]="headings"
        self.Library_table.pack(fill=BOTH,expand=1)

        self.Library_table.column("membertype",width=100)
        self.Library_table.column("prnno",width=100)
        self.Library_table.column("id",width=100)
        self.Library_table.column("firstname",width=100)
        self.Library_table.column("lastname",width=100)
        self.Library_table.column("address1",width=100)
        self.Library_table.column("address2",width=100)
        self.Library_table.column("postid",width=100)
        self.Library_table.column("mobile",width=100)
        self.Library_table.column("bookid",width=100)
        self.Library_table.column("booktitle",width=100)
        self.Library_table.column("author",width=100)
        self.Library_table.column("dateborrowed",width=100)
        self.Library_table.column("datedue",width=100)
        self.Library_table.column("days",width=100)
        self.Library_table.column("latereturnfine",width=100)
        self.Library_table.column("dateoverdue",width=100)
        self.Library_table.column("finalprice",width=100)

        self.fetch_data()
        self.Library_table.bind("<<ButtonRelease-1>>",self.get_cursor)

    def add_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="",database="vedanti")
        my_cursor=conn.cursor()
        my_cursor.execute("insert into library values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
        self.member_var.get(),
        self.prn_var.get(),
        self.id_var.get(),
        self.firstname_var.get(),
        self.lastname_var.get(),
        self.address1_var.get(),
        self.address2_var.get(),
        self.postcode_var.get(),
        self.mobile_var.get(),
        self.bookid_var.get(),
        self.booktitle_var.get(),
        self.author_var.get(),
        self.dateborrowed_var.get(),
        self.datedue_var.get(),
        self.daysonbook_var.get(),
        self.latereturnfine_var.get(),
        self.dateoverdue_var.get(),
        self.finalprice_var.get(),
        ))
        conn.commit()
        self.fetch_data()
        conn.close()

        messagebox.showinfo("success","member has been inserted successfully")

    def update(self):
                conn = mysql.connector.connect(host="localhost", username="root", password="", database="vedanti")
                my_cursor = conn.cursor()
                my_cursor.execute("update library set Member=%s,ID=%s,FirstName=%s,LastName=%s,Address1=%s,Address2=%s,Postcode=%s,Mobile=%s,Bookid=%s,booktitle=%s,Author=%s,dateborrowed=%s,datedue=%s,daysonbook=%s,latereturnfine=%s,dateoverdue=%s,finalprice=%s where PRN_NO=%s",(
                    self.member_var.get(),
                    self.id_var.get(),
                    self.firstname_var.get(),
                    self.lastname_var.get(),
                    self.address1_var.get(),
                    self.address2_var.get(),
                    self.postcode_var.get(),
                    self.mobile_var.get(),
                    self.bookid_var.get(),
                    self.booktitle_var.get(),
                    self.author_var.get(),
                    self.dateborrowed_var.get(),
                    self.datedue_var.get(),
                    self.daysonbook_var.get(),
                    self.latereturnfine_var.get(),
                    self.dateoverdue_var.get(),
                    self.finalprice_var.get(),
                    self.prn_var.get(),
                ))
                conn.commit()
                self.fetch_data
                self.reset
                conn.close()

                messagebox.showinfo("success","Member has been updated")

    def fetch_data(self):
        conn = mysql.connector.connect(host="localhost", username="root", password="", database="vedanti")
        my_cursor = conn.cursor()
        my_cursor.execute("select * from library")
        rows=my_cursor.fetchall()

        if len(rows)!=0:
            self.Library_table.delete(*self.Library_table.get_children())
            for i in rows:
              self.Library_table.insert("",END,values=i)
            conn.commit()
            conn.close()

    def get_cursor(self,event=""):
        cursor_row=self.Library_table.focus()
        content=self.Library_table.item(cursor_row)
        row=content['values']

        self.member_var.set(row[0])
        self.prn_var.set(row[1])
        self.id_var.set(row[2])
        self.firstname_var.set(row[3])
        self.lastname_var.set(row[4])
        self.address1_var.set(row[5])
        self.address2_var.set(row[6])
        self.postcode_var.set(row[7])
        self.mobile_var.set(row[8])
        self.bookid_var.set(row[9])
        self.booktitle_var.set(row[10])
        self.author_var.set(row[11])
        self.dateborrowed_var.set(row[12])
        self.datedue_var.set(row[13])
        self.daysonbook_var.set(row[14])
        self.latereturnfine_var.set(row[15])
        self.dateoverdue_var.set(row[16])
        self.finalprice_var.set(row[17])

    def ShowData(self):
        self.txtBox.insert(END,"Member Type\t\t"+self.member_var.get()+"\n")
        self.txtBox.insert(END, "PRN NO\t\t" + self.prn_var.get() + "\n")
        self.txtBox.insert(END, "ID NO\t\t" + self.id_var.get() + "\n")
        self.txtBox.insert(END, "FirstName\t\t" + self.firstname_var.get() + "\n")
        self.txtBox.insert(END, "LastName\t\t" + self.lastname_var.get() + "\n")
        self.txtBox.insert(END, "Address 1\t\t" + self.address1_var.get() + "\n")
        self.txtBox.insert(END, "Address2\t\t" + self.address2_var.get() + "\n")
        self.txtBox.insert(END, "Post Code\t\t" + self.postcode_var.get() + "\n")
        self.txtBox.insert(END, "Mobile No\t\t" + self.mobile_var.get() + "\n")
        self.txtBox.insert(END, "Book Id\t\t" + self.bookid_var.get() + "\n")
        self.txtBox.insert(END, "Book Title\t\t" + self.booktitle_var.get() + "\n")
        self.txtBox.insert(END, "Author\t\t" + self.Author_var.get() + "\n")
        self.txtBox.insert(END, "DateBorrowed\t\t" + self.dateborrowed_var.get() + "\n")
        self.txtBox.insert(END, "DateDue\t\t" + self.datedue_var.get() + "\n")
        self.txtBox.insert(END, "DaysOnBook\t\t" + self.daysonbook_var.get() + "\n")
        self.txtBox.insert(END, "LateReturnFine\t\t" + self.latereturnfine_var.get() + "\n")
        self.txtBox.insert(END, "DateOverDue\t\t" + self.dateoverdue_var.get() + "\n")
        self.txtBox.insert(END, "FinalPrice\t\t" + self.finalprice_var.get() + "\n")

    def reset(self):
        self.member_var.set(""),
        self.prn_var.set(""),
        self.id_var.set(""),
        self.firstname_var.set(""),
        self.lastname_var.set(""),
        self.address1_var.set(""),
        self.address2_var.set(""),
        self.postcode_var.set(""),
        self.mobile_var.set(""),
        self.bookid_var.set(""),
        self.booktitle_var.set(""),
        self.author_var.set(""),
        self.dateborrowed_var.set(""),
        self.datedue_var.set(""),
        self.daysonbook_var.set(""),
        self.latereturnfine_var.set(""),
        self.dateoverdue_var.set(""),
        self.finalprice_var.set(""),
        self.txtBox.delete("1.0",END)

    def iExit(self):
        iExit=tkinter.messagebox.askyesno("Library management system","Do you want to exit")
        if iExit>0:
            self.root.destroy()
            return


    def delete(self):
        if self.prn_var.get()=="" or self.id_var.get()=="":
            messagebox.showerror("error","First select the Member")
        else:
            conn = mysql.connector.connect(host="localhost", username="root", password="", database="vedanti")
            my_cursor = conn.cursor()
            query="delete from library where PRN_NO=%s"
            value=(self.prn_var.get(),)
            my_cursor.execute(query,value)

            conn.commit()
            self.fetch_data()
            self.reset()
            conn.close()

            messagebox.showinfo("success","Member has been deleted")

















if __name__ == '__main__':
    root=Tk()
    obj=LibraryManagementSystem(root)
    root.mainloop()
