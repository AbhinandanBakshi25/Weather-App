from tkinter import *
from tkinter import ttk
import requests
from PIL import Image, ImageTk

from PIL import Image, ImageTk   

def data_get():
    city = city_name.get()
    data = requests.get(
        f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=fbb1ce9ced683b241e7249baeb46426d"
    ).json()

    w_label1.config(text=data["weather"][0]["main"])
    wb_label1.config(text=data["weather"][0]["description"])
    temp_label1.config(text=str(int(data["main"]["temp"] - 273.15)) + " °C")
    per_label1.config(text=str(data["main"]["pressure"]) + " hPa")


win = Tk()
win.title("Weather App")
win.geometry("500x570")

bg_img = Image.open("sky.jpg") 
bg_img = bg_img.resize((500, 570))  
bg_photo = ImageTk.PhotoImage(bg_img)

bg_label = Label(win, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)


name_label = Label(win, text="Weather App", font=("Times New Roman", 30, "bold"), bg="lightblue")
name_label.place(x=25, y=50, height=50, width=450)

city_name = StringVar()
list_name = ["Andhra Pradesh","Arunachal Pradesh","Assam","Bihar","Chhattisgarh","Goa","Gujarat","Haryana",
             "Himachal Pradesh","Jharkhand","Karnataka","Kerala","Madhya Pradesh","Maharashtra","Manipur",
             "Meghalaya","Mizoram","Nagaland","Odisha","Punjab","Rajasthan","Sikkim","Tamil Nadu","Telangana",
             "Tripura","Uttar Pradesh","Uttarakhand","West Bengal"]

com = ttk.Combobox(win, values=list_name, font=("Times New Roman", 20), textvariable=city_name)
com.place(x=25, y=120, height=50, width=450)

done_button = Button(win, text="Done", font=("Times New Roman", 20, "bold"), command=data_get, bg="lightyellow")
done_button.place(y=190, height=50, width=100, x=200)

w_label = Label(win, text="Weather Climate", font=("Times New Roman", 20), bg="lightblue")
w_label.place(x=25, y=260, height=50, width=210)

w_label1 = Label(win, text="", font=("Times New Roman", 20), bg="white")
w_label1.place(x=250, y=260, height=50, width=210)

wb_label = Label(win, text="Weather Description", font=("Times New Roman", 17), bg="lightblue")
wb_label.place(x=25, y=330, height=50, width=210)

wb_label1 = Label(win, text="", font=("Times New Roman", 17), bg="white")
wb_label1.place(x=250, y=330, height=50, width=210)

temp_label = Label(win, text="Temperature", font=("Times New Roman", 20), bg="lightblue")
temp_label.place(x=25, y=400, height=50, width=210)

temp_label1 = Label(win, text="", font=("Times New Roman", 20), bg="white")
temp_label1.place(x=250, y=400, height=50, width=210)

per_label = Label(win, text="Pressure", font=("Times New Roman", 20), bg="lightblue")
per_label.place(x=25, y=470, height=50, width=210)

per_label1 = Label(win, text="", font=("Times New Roman", 20), bg="white")
per_label1.place(x=250, y=470, height=50, width=210)

win.mainloop()
