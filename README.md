<div align="center">
  <strong>🐍 💧 🔫 ✨</strong>
  <h1 align="center">Snake • Water • Gun</h1>

  <p align="center">
    A jungle-themed classic hand game 🌿
    <br>
    Built with Python backend and a sprinkle of JavaScript magic ✨
  </p>

  <br>

  <p>
    <a href="#-features">✨ Features</a>
    ·
    <a href="#-how-to-play">🎮 How to Play</a>
    ·
    <a href="#-local-development">💻 Local Dev</a>
    ·
    <a href="#-deploy-to-vercel">🚀 Deploy</a>
  </p>

  <br>

</div>

---

## 🌿 A little introduction

This is a fun twist on the classic hand game I grew up playing! 🌸 Snake Water Gun is a game of luck, strategy, and a little bit of Python magic — where you battle against the computer in a match of speed and intuition.

Built during a cozy evening of coding, this project brings together a responsive frontend with a Python-powered backend. Every move you make is processed by Python, which picks its own move and decides the winner. It's simple, it's fun, and most importantly — it works! 🎉

## 💌 Take a peek around

| ୨୧                    | What you'll find                                                                        |

| :-------------------- | :-------------------------------------------------------------------------------------- |

| 🐍 **The Snake**      | A graceful creature that drinks water 🌿                                                |

| 💧 **The Water**      | The snake's favorite drink — it drinks and wins! 🌊                                    |

| 🔫 **The Gun**        | Shoots snake down — the gun wins, but fears water! 💀                              |

## 🎀 How this game works

### The Rules (in a nutshell):
- 🐍 Snake drinks 💧 Water → **Snake wins!**
- 💧 Water rusts 🔫 Gun → **Water wins!**
- 🔫 Gun shoots 🐍 Snake → **Gun wins!**
- Same move = draw! 🤝

### The architecture:
- **Frontend**: HTML, CSS, and JavaScript (responsive, jungle design ✨)
- **Backend**: Python serverless function on Vercel (stateless game engine 🐍)
- **Or**: Local Python server for development
- **Game state**: Managed on the browser side (sent to Python with each request)

## 🫧 How to play

### Playing the game:
- Click on one of the three move cards (Snake, Water, or Gun)
- Wait for Python to pick its move 🐍
- See who wins and update the scoreboard
- Keep playing until you're satisfied!
- Click "Reset scores" to start fresh 🔄
- Use keyboard shortcuts: **S** (Snake), **W** (Water), **G** (Gun)

## 🚀 Local Development

### Option 1: Simple Python Server (Recommended for Windows)

This works without Vercel and avoids Windows symlink issues:

1. Make sure you have Python 3.8+ installed
2. Open your terminal/command prompt
3. Navigate to the project folder:
   ```cmd
   cd D:\Coding\SWG
   ```
4. Run the server:
   ```cmd
   python server.py
   ```
5. Open **http://localhost:8080** in your browser
6. Start playing! 🎮

### Option 2: Vercel CLI

1. Make sure you have Node.js and Vercel CLI installed:
   ```cmd
   npm install -g vercel
   ```

2. Run the local dev server:
   ```cmd
   vercel dev
   ```

3. Open the local URL and start playing!

> **Note**: If you encounter symlink errors on Windows, use the Python server option above or downgrade Vercel:
> ```cmd
> npm install -g vercel@33
> ```

## 🚀 Deploy to Vercel

### Git deployment
1. Push this project to a GitHub repository
2. In Vercel, choose **Add New → Project** and import the repository
3. Keep the project root as the repository root
4. No build command or output directory needed
5. Deploy and start sharing your game! 🎮

### Vercel CLI
From the project root:
```cmd
vercel
```

For production deployment:
```cmd
vercel --prod
```

## 🧪 The look & feel

This game features:
- ✨ A jungle-themed design with soft gradients and rounded corners
- 🎨 Responsive layout that works on phones and desktops
- 🐍 Clean Python backend with clear, easy-to-read code
- 🔄 Instant updates with smooth animations
- 📊 Real-time scoreboard and round history
- 🎹 Keyboard shortcuts for quick play
- 💫 Ambient background animations

## 📁 Project Structure

```
SWG/
├── index.html          # Main HTML file
├── server.py           # Local development server (Python)
├── vercel.json         # Vercel deployment config
├── .gitignore          # Git ignore rules
├── assets/
│   ├── style.css       # Jungle-themed CSS
│   └── app.js          # Game logic (JavaScript)
└── api/
    └── play.py         # Python backend (Vercel)
```

## 🔒 License

This project is open source and available under the MIT License. Feel free to use, modify, and share it!

## A little thanks

Thanks for stopping by and checking out this jungle-themed game! This project represents a little bit of Python practice, a lot of cozy coding, and a whole lot of fun. If you enjoyed it, maybe play one more round? 🌿

---

<div align="center">
<p align="center">
  <br>
  <strong>Snake 🐍 Water 💧 Gun 🔫</strong>
  <br>
  <sub>Made with ♡ during a cozy coding session</sub>
</p>
</div>
