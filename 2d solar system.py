import math
import tkinter as tk
from tkinter import ttk

W, H = 1200, 820
BG = "#000102"
BODIES = [
    ("Mercury", .387, .383, 87.97, "#a9a6a0", .206, 7.0, "Smallest planet; extreme temperature swings."),
    ("Venus", .723, .949, 224.7, "#e8bd75", .007, 3.39, "Dense CO₂ atmosphere and runaway greenhouse effect."),
    ("Earth", 1, 1, 365.256, "#48a7ff", .017, 0, "Our home. One natural satellite: the Moon."),
    ("Mars", 1.524, .532, 686.98, "#ed684c", .093, 1.85, "A cold desert world with the largest volcano in the Solar System."),
    ("Jupiter", 5.203, 11.21, 4332.6, "#d5a77d", .049, 1.3, "Gas giant with powerful storms, including the Great Red Spot."),
    ("Saturn", 9.537, 9.45, 10759, "#e5cf91", .057, 2.49, "Gas giant surrounded by broad, bright rings."),
    ("Uranus", 19.19, 4.01, 30687, "#7bd9dc", .046, .77, "Ice giant rotating almost on its side."),
    ("Neptune", 30.07, 3.88, 60190, "#567bff", .010, 1.77, "Distant ice giant with supersonic winds."),
]

class SolarSim:
    def __init__(self, root):
        self.root = root; root.title("Solar System Explorer"); root.configure(bg=BG); root.geometry("1200x820")
        self.day = 0.0; self.speed = 20; self.zoom = 1.0; self.paused = False; self.show_orbits = True; self.labels = True; self.selected = "Earth"
        top = tk.Frame(root, bg="#0b1223", padx=18, pady=12); top.pack(fill="x")
        bar=tk.Frame(root,bg="#0b1223",padx=15,pady=8);bar.pack(fill="x")
        self.play=tk.Button(bar,text="❚❚  Pause",command=self.toggle,bg="#17243b",fg="white",relief="flat",padx=12);self.play.pack(side="left",padx=4)
        tk.Button(bar,text="⟲ Reset",command=self.reset,bg="#17243b",fg="white",relief="flat",padx=12).pack(side="left",padx=4)
        tk.Label(bar,text="Time speed",bg="#0b1223",fg="#b5c4dc").pack(side="left",padx=(22,4))
        self.speedvar=tk.IntVar(value=20); ttk.Scale(bar,from_=1,to=120,variable=self.speedvar,orient="horizontal",length=150).pack(side="left")
        tk.Button(bar,text="−",command=lambda:self.change_zoom(.85),bg="#17243b",fg="white",relief="flat",width=3).pack(side="right",padx=3)
        tk.Button(bar,text="+",command=lambda:self.change_zoom(1.18),bg="#17243b",fg="white",relief="flat",width=3).pack(side="right",padx=3)
        tk.Button(bar,text="Labels",command=self.toggle_labels,bg="#17243b",fg="white",relief="flat",padx=10).pack(side="right",padx=8)
        self.canvas=tk.Canvas(root,width=W,height=H-130,bg=BG,highlightthickness=0);self.canvas.pack(fill="both",expand=True)
        self.info=tk.Label(root,text="",anchor="w",justify="left",bg="#0b1223",fg="#d7e1f1",font=("Segoe UI",10),padx=18,pady=12);self.info.pack(fill="x")
        self.canvas.bind("<Button-1>",self.click);self.canvas.bind("<MouseWheel>",lambda e:self.change_zoom(1.1 if e.delta>0 else .9))
        self.stars=[(i*7919%1200,(i*3571)%690,(i%3)+1) for i in range(180)]
        self.draw();self.tick()
    def toggle(self): self.paused=not self.paused;self.play.config(text="▶  Play" if self.paused else "❚❚  Pause")
    def reset(self): self.day=0;self.zoom=1;self.draw()
    def toggle_labels(self): self.labels=not self.labels;self.draw()
    def change_zoom(self,z): self.zoom=max(.45,min(1.7,self.zoom*z));self.draw()
    def coords(self,b,i):
        a=b[1];e=b[5];period=b[3];ang=2*math.pi*self.day/period+i*.71
        r=a*(1-e*e)/(1+e*math.cos(ang));x=r*math.cos(ang);y=r*math.sin(ang)*math.cos(math.radians(b[6]))
        scale=13.4*self.zoom
        return 600+x*scale,335+y*scale
    def draw(self):
        c=self.canvas;c.delete("all")
        for x,y,r in self.stars:c.create_oval(x,y,x+r,y+r,fill="#73819b",outline="")
        c.create_text(18,16,text=f"DAY {self.day:,.0f}     YEAR {self.day/365.256:,.2f}",fill="#8295b6",anchor="nw",font=("Segoe UI",10,"bold"))
        if self.show_orbits:
            for b in BODIES:
                rad=b[1]*13.4*self.zoom;c.create_oval(600-rad,335-rad,600+rad,335+rad,outline="#1b2b46",width=1)
        c.create_oval(587,322,613,348,fill="#ffd15e",outline="#fff0ad",width=2);c.create_text(600,306,text="SUN",fill="#ffdc80",font=("Segoe UI",9,"bold"))
        for i,b in enumerate(BODIES):
            x,y=self.coords(b,i);radius=max(3,min(13,3.3+b[2]*.45))
            if b[0]=="Saturn":c.create_oval(x-radius*1.8,y-radius*.6,x+radius*1.8,y+radius*.6,outline="#d9c695",width=2)
            c.create_oval(x-radius,y-radius,x+radius,y+radius,fill=b[4],outline="#ffffff" if b[0]==self.selected else "")
            if self.labels:c.create_text(x+radius+5,y,text=b[0],fill="#d2ddef",anchor="w",font=("Segoe UI",9))
        self.update_info()
    def click(self,e):
        for i,b in enumerate(BODIES):
            x,y=self.coords(b,i)
            if (x-e.x)**2+(y-e.y)**2<24**2:self.selected=b[0];self.draw();return
    def update_info(self):
        b=next(x for x in BODIES if x[0]==self.selected)
        self.info.config(text=f"{b[0].upper()}    |    Mean distance from Sun: {b[1]:g} AU    |    Orbital period: {b[3]:,.2f} days    |    Eccentricity: {b[5]:.3f}    |    Inclination: {b[6]:g}°\n{b[7]}")
    def tick(self):
        if not self.paused:self.day+=max(1,self.speedvar.get())*.25;self.draw()
        self.root.after(40,self.tick)

if __name__=="__main__":
    root=tk.Tk();SolarSim(root);root.mainloop()
