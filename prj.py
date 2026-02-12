import turtle
screen = turtle.Screen()
t = turtle.Turtle()
text = turtle.Turtle()
width = 240
height = 100
radius = 20
width2 = 100
height2 = 100
screen.tracer(0)
l=1
start_used = False
fish = turtle.Turtle()
fish.penup()

screen.addshape("la1.gif")
screen.addshape("la2.gif")
screen.addshape("la3.gif")
screen.addshape('la4.gif')
screen.addshape('l5.gif')    

def hmp():
    screen.setup(width=1100, height=800)
    screen.bgcolor("#E8FEFF")
    t.hideturtle()
    t.penup()
    t.speed(1000)
    text.speed(1000)
    t.goto(0,150)
    t.color("black")

    t.write(
        "Under The Ocean",
        align="center",
        font=("Arial", 90, "bold")
    )
    t.goto(0,100)
    t.write(
        "by Sutthidol Songsripipat",
        align="center",
        font=("Arial", 20, "bold")
    )
    t.goto(-120,-100)
    t.color('white')
    t.begin_fill()

    
    for _ in range(2):
        t.forward(width - radius)
        t.circle(radius, 90)
        t.forward(height - radius)
        t.circle(radius, 90)
    
    t.end_fill()
    text.hideturtle()
    text.penup()
    text.goto(-10, -70)
    text.color("black")
    text.write(
    "START", align="center",
    font=("Arial", 40, "bold")
    )
def laone ():
    text.clear()
    t.clear()
    text.goto(0, 0)
    t.speed(3)
    text.speed(3)
    t.goto(400,250)
    screen.bgcolor("#aacbd1")
    t.color('white')
    t.begin_fill()
    for _ in range(2):
        t.forward(width2 - radius)
        t.circle(radius, 90)
        t.forward(height2 - radius)
        t.circle(radius, 90)
    
    t.end_fill()
    text.hideturtle()
    text.penup()
    text.goto(440, 250)
    text.color("black")
    text.write(
    "⬇", align="center",
    font=("Arial", 70, "bold")
    )
    text.goto(-100,270)
    text.write(
    "Sunlight Zone (0–200 m):", align="center",
    font=("Arial", 55, "bold")
    )
    text.goto(-220,50)
    text.write(
    "Where most marine life and sunlight are found,\nsharks, tuna, dolphins, sea turtles, jellyfish, \nseals, coral, plankton\n20–30 °C \n1–20 atm", align="center",
    font=("Arial", 20, "bold")
    )
    fish.goto(0,-200)
    fish.shape('la1.gif')
    screen.update()

def latwo():
    text.clear()
    t.clear()
    text.goto(0, 0)
    t.speed(3)
    text.speed(3)
    t.goto(400,250)
    screen.bgcolor("#568e99")
    t.color('white')
    t.begin_fill()
    for _ in range(2):
        t.forward(width2 - radius)
        t.circle(radius, 90)
        t.forward(height2 - radius)
        t.circle(radius, 90)
    
    t.end_fill()
    text.hideturtle()
    text.penup()
    text.goto(440, 250)
    text.color("black")
    text.write(
    "⬇", align="center",
    font=("Arial", 70, "bold")
    )
    t.goto(400,100)
    t.begin_fill()
    for _ in range(2):
        t.forward(width2 - radius)
        t.circle(radius, 90)
        t.forward(height2 - radius)
        t.circle(radius, 90)
    t.end_fill()
    text.goto(440, 100)
    text.color("black")
    text.write(
    "⬆", align="center",
    font=("Arial", 70, "bold")
    )
    text.goto(-100,270)
    text.write(
    "Twilight Zone (200–1000 m):", align="center",
    font=("Arial", 50, "bold"))
    text.goto(-200,60)
    text.write(
    "Very little light temperatures begin to drop.\nfish:fangtooth,anglerfish,viperfish,strawberry squid\n,bristlemouth and various jellyfish\n5–20 °C\n20–100 atm", align="center",
    font=("Arial", 20, "bold")
    )

    fish.hideturtle()
    fish.shape("la2.gif")
    fish.goto(0, -200)
    fish.showturtle()
    screen.update()

def lathree():
    text.clear()
    t.clear()
    text.goto(0, 0)
    t.speed(3)
    text.speed(3)
    t.goto(400,250)
    screen.bgcolor("#285c66")
    t.color('white')
    t.begin_fill()
    for _ in range(2):
        t.forward(width2 - radius)
        t.circle(radius, 90)
        t.forward(height2 - radius)
        t.circle(radius, 90)
    
    t.end_fill()
    text.hideturtle()
    text.penup()
    text.goto(440, 250)
    text.color("black")
    text.write(
    "⬇", align="center",
    font=("Arial", 70, "bold")
    )
    text.goto(-94,270)
    text.write(
    "Midnight Zone (1,000–4,000 m):", align="center",
    font=("Arial", 46, "bold"))
    text.goto(-177,90)
    text.write(
    "Pitch black the deep ocean officially begins here.\nfish:Anglerfish,Vampire squid Isopods,Dumbo octopus\n5–20 °C\n20–100 atm", align="center",font=("Arial", 20, "bold"))
    t.goto(400,100)
    t.begin_fill()
    for _ in range(2):
        t.forward(width2 - radius)
        t.circle(radius, 90)
        t.forward(height2 - radius)
        t.circle(radius, 90)
    t.end_fill()
    text.goto(440, 100)
    text.write(
    "⬆", align="center",
    font=("Arial", 70, "bold")
    )
    fish.hideturtle()
    fish.shape("la3.gif")
    fish.goto(0, -200)
    fish.showturtle()
    screen.update()

def lafo():
    text.clear()
    t.clear()
    text.goto(0, 0)
    t.speed(3)
    text.speed(3)
    t.goto(400,250)
    screen.bgcolor("#002449")
    t.color('white')
    t.begin_fill()
    for _ in range(2):
        t.forward(width2 - radius)
        t.circle(radius, 90)
        t.forward(height2 - radius)
        t.circle(radius, 90)
    t.end_fill()
    text.hideturtle()
    text.penup()
    text.goto(440, 250)
    text.color("black")
    text.write(
    "⬇", align="center",
    font=("Arial", 70, "bold")
    )
    t.goto(400,100)
    t.begin_fill()
    for _ in range(2):
        t.forward(width2 - radius)
        t.circle(radius, 90)
        t.forward(height2 - radius)
        t.circle(radius, 90)
    t.end_fill()
    text.goto(440, 100)
    text.write(
    "⬆", align="center",
    font=("Arial", 70, "bold")
    )
    text.color('white')
    text.goto(-94,270)
    text.write(
    "Abyssal Zone (4,000–6,000 m):", align="center",
    font=("Arial", 46, "bold"))
    text.goto(-177,90)
    text.write(
    "Near-freezing temperatures and immense pressure.\nfish:Tripod fish,Rattail fish,Giant squid,Sea cucumber\n2 C\n400–600 atm", align="center",font=("Arial", 20, "bold"))

   
    fish.hideturtle()
    fish.shape("la4.gif")
    fish.goto(0, -200)
    fish.showturtle()
    screen.update()

def lafi():
    text.clear()
    t.clear()
    text.goto(0, 0)
    t.speed(3)
    text.speed(3)
    t.goto(400,250)
    screen.bgcolor("#00252c")
    t.color('white')
    t.begin_fill()
    for _ in range(2):
        t.forward(width2 - radius)
        t.circle(radius, 90)
        t.forward(height2 - radius)
        t.circle(radius, 90)
    t.end_fill()
    text.hideturtle()
    text.penup()
    text.goto(440, 250)
    text.color("black")
    text.write(
    "⬇", align="center",
    font=("Arial", 70, "bold")
    )
    t.goto(400,100)
    t.begin_fill()
    for _ in range(2):
        t.forward(width2 - radius)
        t.circle(radius, 90)
        t.forward(height2 - radius)
        t.circle(radius, 90)
    t.end_fill()
    text.goto(440, 100)
    text.write(
    "⬆", align="center",
    font=("Arial", 70, "bold")
    )
    text.color('white')
    text.goto(-110,270)
    text.write(
    "Hadal Zone (6,000–11,000 m)", align="center",
    font=("Arial", 46, "bold"))
    text.goto(-240,90)
    text.write(
    "Found only in deep V-shaped trenches.\nfish:Snailfish,pearlfish,grenadiers,cusk-eel\n1 C\n600-1100 atm", align="center",font=("Arial", 20, "bold"))

   
    fish.hideturtle()
    fish.shape("l5.gif")
    fish.goto(0, -200)
    fish.showturtle()
    screen.update()
    
def check_click(x, y):
    if (-120 <= x <= -120 + width) and (-100 <= y <= -100 + height):
        global start_used,l

        if not start_used:
            start_used = True
            laone()
    elif (400 <= x <= 400 + width2) and (250 <= y <= 250 + height2):
        l+=1
        if l==2:
            latwo()
        elif l==3:
            lathree()
        elif l==4:
            lafo()
        elif l==5:
            lafi()

    elif (400 <= x <= 400 + width2) and (100 <= y <= 100 + height2):
        l-=1
        if l==1:
            laone()
        elif l==2:
            latwo()
        elif l==3:
            lathree()
        elif l==4:
            lafo()


hmp()
screen.onscreenclick(check_click)
screen.mainloop()
