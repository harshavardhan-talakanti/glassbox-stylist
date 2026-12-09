\# GlassBox Stylist



My personal project. Basically you sit in front of the webcam, it measures your face, guesses the face shape and then asks Gemini what glasses will suit you. I didn't want to just trust the AI blindly, so my code checks the answer also.



!\[demo](demo.gif)



\## Why I made it different



There are many face shape and glasses apps already. Most of them just tell you a shape, or let the AI say whatever it wants. I wanted to try something a bit more careful:



\- the AI is not free to suggest anything, it can only pick from the frame list I gave for that shape

\- my own code checks the AI answer after, and shows pass or fail on the screen

\- I am showing the real accuracy (about 54% on 999 unseen photos), not saying it is perfect

\- the face shape part is a small decision tree, so I can explain exactly why it picked a shape



\## How it works



```mermaid

flowchart LR

&#x20;   A\[webcam] --> B\[mediapipe face points]

&#x20;   B --> C\[5 ratios]

&#x20;   C --> D\[decision tree - face shape]

&#x20;   D --> E\[allowed frames]

&#x20;   E --> F\[gemini advice]

&#x20;   F --> G\[self check]

```



MediaPipe gives points on the face and from those I calculate 5 ratios - face length, jaw, forehead, chin width and chin angle. Everything is divided by the cheek width, so it doesn't matter how close you sit to the camera.



Then a small decision tree picks one of 5 shapes (heart, oblong, oval, round, square). I didn't pick the numbers in the tree by hand, scikit-learn found them from around 4000 labelled photos.



Press s and Gemini gives advice, but only from the frame list I kept for that shape. After that the self check sees if it mentioned the right face shape and didn't sneak in some other frame style.



\## Running it



```

pip install -r requirements.txt

python face\_points.py

```



You need the face\_landmarker.task model from MediaPipe in the same folder, and GEMINI\_API\_KEY set as env variable. Key is not in the code.



s = ask stylist, q = quit



\## Tests



10 pytest tests - face shape tree, frame lists and the self check. They use dummy numbers and dummy text, so no camera or API key needed.



```

pytest test\_glassbox.py -v

```



Or with docker, this just runs the tests:



```

docker build -t glassbox .

docker run glassbox

```



\## Results



Tested on 999 photos the tree never saw. My first version got about 29% right, decision tree gets about 54%. Random guess would be 20%. Face shape labels are honestly subjective, so still a work in progress.



\## Problems right now



\- only 5 shapes, no diamond or triangle yet

\- label keeps jumping between shapes sometimes

\- gemini gives 503 (busy) sometimes, just press s again



\## What I want to improve



\- smooth the label over few frames so it stops jumping

\- more shapes and more labelled photos

\- show the advice in the window itself, right now it only prints in terminal

