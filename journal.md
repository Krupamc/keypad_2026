# Journal.md
A little bit about my process of making this. This project was my first with CAD, KMK, as well as PCB design. I started this project in Stardance and got my parts from it, however I was never able to ship it as it was not done.

---

# Stardance devlog:

## 4h 4m 45s logged:
MacroPad Schematic Plan. Just a little messing around.
<img width="1262" height="770" alt="image" src="https://github.com/user-attachments/assets/b4962f87-a632-4543-8b27-9f23e567c437" />


## 1h 14m 30s logged
### PCB TIME:
I just finished my design for my pcb and started learning fusion. Yikes ;) Let me know how this looks
<img width="1125" height="900" alt="image" src="https://github.com/user-attachments/assets/73ed5cd3-6251-4d61-a7ee-3e987562b30b" />


## 3h 41m 48s logged
### FINALLY!
I finished writing all of the code for my macropad today. (I love procrastinating Fusion :) The macropad has a couple of functions. The rotary encoder will switch the layers on KMK. (0-2 right now but planned expansion to 0-4) The leds will light up according to the layer as well as all change color. The oled screen (up top) will display the current layer, an image, and the functions on the layer. On each layer the 4 different keys will do different functions

They are as such:
Copy, Paste, Redo, and redo.
CTRL + F, clipboard, File explorer, and Screenshot.
Pause/unpause, mute/unmute discord mic, defen discord, mute pc.
<img width="798" height="377" alt="image" src="https://github.com/user-attachments/assets/169c66d7-9130-4926-8e3e-6229a4ea0896" />

## 1h 43m logged
### Fusion!
Started making the case for my macropad
<img width="1330" height="900" alt="image" src="https://github.com/user-attachments/assets/c18b5ff2-3fe7-4194-b365-cf8d92e51496" />


## 11h 25m 3s logged
### Case work!
Hey hey hey, I know it has been like three months but I can explain…

### Why so long?
Well to be honest, I do NOT like fusion. I hate geometry and by extension cad. This project is my first time ever doing it so it took a lot of youtube videos, advise, and procrastination to get here.

### The Case:
The case is pretty simple, it has the top piece with cutouts for the OLED, rotary encoder, keys, as well as holes for the LEDs to shine through. (I will fillet everything at the end) It also has holes for the heat inserts to melt into. The bottom case has the actual walls of the case, holes for the screws, standoffs for the pcb, as well as the USB C cutout.

This is definitely not my cup of tea lol.
<img width="1230" height="900" alt="image" src="https://github.com/user-attachments/assets/cc9dd3d6-1307-4acd-99fd-dcc82a9b61f8" />
<img width="1340" height="852" alt="image" src="https://github.com/user-attachments/assets/9060ad9a-2576-4a27-9fe9-5564c91f49e2" />
<img width="742" height="637" alt="image" src="https://github.com/user-attachments/assets/5cb52c30-81b4-4910-ade0-2235eadb355c" />
<img width="725" height="900" alt="image" src="https://github.com/user-attachments/assets/64146bc4-570b-4249-97c0-b5dae5ed36ff" />

## 1h 46m logged
### Prepare for Submition for Funding

#### CAD:
Man this project has taught me how much I hate fusion 😭. But I had to learn it eventually right?
I added a 45 degree one inch feet to match with my keyboard. I also added small insert holes for me to put rubber feet (or more realistically hot glue).
#### PCB:
I spent some time error checking and making the pcb production ready. I created my own footprint for the XAOI to get it to fit on my pcb. I wanted the USB to stick out to reduce the length of cable required to go in.
<img width="1342" height="900" alt="image" src="https://github.com/user-attachments/assets/b9ee11a1-6629-4d47-8bb0-618444b3f8d4" />
<img width="1112" height="791" alt="image" src="https://github.com/user-attachments/assets/3975c0fe-31c8-43b8-9958-59aecccb04ef" />
<img width="1230" height="900" alt="image" src="https://github.com/user-attachments/assets/13d762b9-7c8a-4f5a-ba21-0c766d24a155" />

# Embassy Devlogs. After this time, the timing may be a little wonky as I do not remember the specific times:

## 47m logged
### Final Devlog Before submiting for funding
Hey guys! I am so excited to get this macropad built. I finished setting up the gihub repo and added pictures and I am going to submit my design for review. Wish me Luck!!!
<img width="1230" height="900" alt="image" src="https://github.com/user-attachments/assets/48175ac2-6eac-409f-b32e-36385cfca5f1" />

## 4h 15m logged
### Parts and Build:
I finally got my design approved and got the parts. I started getting to work right away. I spent like 15m trying to figure out how I would attach the headers ;-;. I soldered on the microcontroller, LEDs, rotary encoder, and screen. All but the screen have been tested and worked.
<img width="1440" height="1920" alt="image" src="https://github.com/user-attachments/assets/65bb47b1-3091-47e5-add9-8226dc34c5f0" />
<img width="1440" height="1920" alt="image" src="https://github.com/user-attachments/assets/9865c93a-8d0c-4142-9d55-831c14257efd" />

## 2h 10 logged:
### Debugging Switches:
I spent a lot of time trying to figure out why some of my switches were not registering. It was due to insufficient solder. I also had a issue with getting the screen to work and it still doesn't. I tried to use duponts to test it as well but it still did not so I assumed it was fried.
<img width="1440" height="1920" alt="image" src="https://github.com/user-attachments/assets/16fd0d21-44f1-4bb4-908e-c40591d5f27c" />
<img width="1440" height="1920" alt="image" src="https://github.com/user-attachments/assets/7a9d538e-248d-40c6-9038-97407d952ec9" />

# 1.5h? logged
## Assembled the case and recoded the program.
![Uploading image.png…]()

DONE. I have been using it so much now lmao
