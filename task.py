import RPi.GPIO as GPIO
import tkinter as tk

GPIO.setmode(GPIO.BOARD)   
red_pin = 11
green_pin = 13
yellow_pin = 15

GPIO.setup(red_pin, GPIO.OUT)
GPIO.setup(green_pin, GPIO.OUT)
GPIO.setup(yellow_pin, GPIO.OUT)


red_pwm = GPIO.PWM(red_pin, 100)     
green_pwm = GPIO.PWM(green_pin, 100)
yellow_pwm = GPIO.PWM(yellow_pin, 100)

red_pwm.start(0)     
yellow_pwm.start(0)


def change_red(val):
    red_pwm.ChangeDutyCycle(int(val))

def change_green(val):
    green_pwm.ChangeDutyCycle(int(val))

def change_yellow(val):
    yellow_pwm.ChangeDutyCycle(int(val))

def close_program():
    red_pwm.stop()
    green_pwm.stop()
    yellow_pwm.stop()
    GPIO.cleanup()
    root.destroy()


root = tk.Tk()
root.title("LED Brightness Control")
root.geometry("300x250")


tk.Label(root, text="Yellow LED Brightness").pack()
tk.Scale(root, from_=0, to=100, orient="horizontal", command=change_red).pack()


tk.Label(root, text="Green LED Brightness").pack()
tk.Scale(root, from_=0, to=100, orient="horizontal", command=change_green).pack()


tk.Label(root, text="Red LED Brightness").pack()
tk.Scale(root, from_=0, to=100, orient="horizontal", command=change_yellow).pack()

tk.Button(root, text="Exit", command=close_program).pack(pady=20)


root.mainloop()
