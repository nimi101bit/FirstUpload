#WritePrompter
import random
import tkinter as tk
from PIL import Image,ImageTk
window=tk.Tk()
window.title("Himalayan@virus.com")
window.configure(bg="#E9C5A2")
window.geometry("600x600")

canvas=tk.Canvas(window,highlightthickness=0,bg="#E9C5A2")
scrollbar=tk.Scrollbar(window,orient="vertical",command="canvas.yview",bg="#E9C5A2")
canvas.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right",fill="y")
canvas.pack(side="left",fill="both",expand=True)

inner_frame=tk.Frame(canvas,bg="#E9C5A2")
window_id = canvas.create_window((0, 0), window=inner_frame, anchor="nw")



def on_frame_configure(event):
  canvas.configure(scrollregion=canvas.bbox("all"))


def on_canvas_configure(event):
  canvas.itemconfig(window_id, width=event.width)


inner_frame.bind("<Configure>", on_frame_configure)
canvas.bind("<Configure>", on_canvas_configure)


text1=tk.Label(inner_frame,text="RightPromptr",font=('Georgia',18,'bold'),fg="#1A4C59",bg="#E9C5A2",wraplength=300)
text1.pack(pady=5)

img1=Image.open(r"IMG_1535.PNG")
img1=img1.resize((50,50))
imgtk=ImageTk.PhotoImage(img1)
labeli=tk.Label(inner_frame,image=imgtk,bg="#E9C5A2")
labeli.pack(padx=1)

text2=tk.Label(inner_frame,text="Use me instead of AI :)",font=('Georgia',15,'bold'),fg="#1A4C59",bg="#E9C5A2",wraplength=250)
text2.pack(pady=9)

text3=tk.Label(inner_frame,text="Prompts will appear here(p.s. Be sure to press the save button!",font=('Georgia',15),fg="#1A4C59",bg="#E9C5A2",wraplength=250)
text3.pack(pady=12)

def func():
    prompts=["Enemies to lovers","Whimsical fairy stumbles into the city","Turn a horrror concept into a comedy",
             "A date with your fictional crush","Things you wish you said at the right time","Vent space",
             "Grocery list","Summarise the latest movie/show/video you watched","Not a prompt but im reading the hunger games and its soooo good",
             "Love letter to a close one","The ingredients for THE perfect sandwich","Damsel in shining armour and her Knight in distress",
             "Cinderella, but her fairy godmother never appears"]
    txt=random.choice(prompts)
    text3.config(text=txt)
    

button=tk.Button(inner_frame,text="click me twin",font=('Georgia',15),fg="#1A4C59",bg="#E9C5A2",command=func)
button.pack(pady=14)

text4=tk.Label(inner_frame,text="You can start writing here~",font=('Georgia',12,'bold'),fg="#1A4C59",bg="#E9C5A2",wraplength=250)
text4.pack(pady=15)


textbox=tk.Text(inner_frame,font=('Georgia',12),fg="#E9C5A2",bg="#1A4C59",height=20,width=60)
textbox.pack(pady=20)

def wordcount(event=None):
    #Creating word count
    words=textbox.get("1.0","end-1c")
    count=len(words.split())
    word_count_label.config(text=f"Words: {count}")

word_count_label = tk.Label(inner_frame, text="Words: 0", bg="#E8C69F", fg="#1B4954", font=("Georgia", 11))
word_count_label.pack(pady=(5, 10))

# Trigger the function whenever a key is released inside the text box
textbox.bind("<KeyRelease>", wordcount)



def saver():
    user_text=textbox.get("1.0",tk.END).strip()#EXTRACT USER TEXT USING GET AND STORE IN TXT FILE
    if user_text:
        with open("story.txt","a") as file:#creating file
            file.write(user_text+"\n")
        textbox.delete("1.0",tk.END)
        word_count_label.config(text="Words: 0")

bt2=tk.Button(inner_frame,text="Save",font=('Georgia',15),fg="#1A4C59",bg="#E9C5A2",command=saver)
bt2.pack(pady=22)





window.mainloop()



