from tkinter import *
from tkinter.colorchooser import askcolor

class Paint(object):
    penSize = 5
    penColor = "black"

    def __init__(self):
        self.window = Tk()

        self.b1 = Button(self.window, text= "Pen")
        self.b1.grid(row = 0, column = 0)

        self.b2 = Button(self.window, text = "Brush")
        self.b2.grid(row = 0, column = 1)

        self.b3 = Button(self.window, text = "Color")
        self.b3.grid(row = 0, column = 2)

        self.b4 = Button(self.window, text = "Eraser")
        self.b4.grid(row = 0, column = 3)

        self.s1 = Scale(self.window, from_ = 1, to = 10, orient= HORIZONTAL)
        self.s1.grid(row = 0, column = 4)

        self.c1 = Canvas(self.window, bg="white", width = 600, height = 600)
        self.c1.grid(row = 1, columnspan= 5)

        self.window.mainloop()

    def setUp(self):
        self.oldx = None
        self.oldy = None

        self.lineWidth = self.s1.get()
        self.color = self.penColor
        self.eraser_on = False
        self.activeButton = self.b1

        self.c1.bind('<B1-Motion>', self.paint)
        self.c1.bind('<ButtonRelease-1>', self.reset)

    def usePen(self):
        self.activeButton(self.b1)
        self.eraser_on = False

    def useBrush(self):
        self.activeButton(self.b2)
        self.eraser_on = False

    def chooseColor(self):
        self.eraser_on = False
        self.color = askcolor(color = self.color)[1]
    
    def eraser(self):
        self.activeButton(self.b4, eraser_mode = True)
    
    def activeButton(self, button, eraser_mode = False):
        self.activeButton.config(relief = RAISED)
        button.config(relief = SUNKEN)
        self.activeButton = button
        self.eraser_on = eraser_mode
    
    def Paint(self, event):
        self.lineWidth = self.s1.get()
        
        if self.eraser_on:
            paintColor = "white"
        else:
            self.color

        if self.oldx and self.oldy:
            self.c1.createline(self.oldx, self.oldy, event.x, event.y, width = self.lineWidth, fill = paintColor, capstyle = "Round", smooth = True, splinesteps = 36)
            self.oldx = event.x
            self.oldy = event.y

    def reset(self, event):
        self.oldx = None
        self.oldy = None

    if __name__ == '__main__':
        Paint()           
                               
        
        
        


    