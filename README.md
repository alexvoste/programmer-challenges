# 🚀 PROGRAMMER // Open Learning Lab & Code Reviews

![Picture](https://wallpapercave.com/wp/wp6514888.jpg)

Welcome to the **PROGRAMMER** hands-on practice repository! This is an open-source learning hub covering everything from **Low-Level System Programming (Assembly, C/C++)** to **High-Level Backend (Go, Python, Rust)**, Algorithms, and Web Systems.

Submit your exercise solutions, algorithms, or mini-projects via **Pull Requests (PRs)** to get a personal code review from the maintainer!

---

## 📁 Repository Structure

Find the language/topic you are currently studying, create a folder named after your **GitHub Username**, and submit your work there!

```text
.
├── 01-system-programming/         # Low-level systems, OS & Drivers
│   ├── assembly/                  # x86_64 / ARM Assembly
│   │   └── <your-github-username>/ # Your ASM solutions & lab work
│   ├── c/                         # Pure C (Pointers, Memory, Syscalls)
│   └── cpp/                       # Modern C++ (C++20/23, OOP, Templates)
│
├── 02-backend-and-infra/          # Backend Engineering & Cloud
│   ├── go/                        # Golang (Goroutines, Services, CLI)
│   ├── python/                    # Python (Asyncio, OOP, Scripts)
│   └── rust/                      # Rust (Ownership, Cargo, Systems)
│
├── 03-web-dev/                    # Web Architecture & Frontend
│   ├── javascript-typescript/     # Core JS & TS
│   └── vue-react/                 # Vue 3, React & Web Apps
│
└── 04-algorithms-and-cs/          # Computer Science Foundations
    ├── data-structures/           # Custom LinkedLists, Trees, Graphs
    └── leetcode-patterns/         # Algorithm problem solving
```

---

## ⚡️ How to Submit Your Work for Code Review

### Step 1: Fork & Clone

1. Click the **`Fork`** button in the top-right corner to copy this repo to your GitHub account.
2. Clone your fork to your machine:

```bash
git clone https://github.com/alexvoste/programmer-challenges
cd programmer-challenges
```

### Step 2: Create a Branch

```bash
git checkout -b solution/language-username
# Example: git checkout -b solution/go-alexdev
```

### Step 3: Create Your Workspace Folder

Navigate to the target category/language and create a folder named after your **GitHub username**:

```bash
# Example for Golang:
cd 02-backend-and-infra/go/
mkdir YOUR-GITHUB-USERNAME
cd YOUR-GITHUB-USERNAME
```

Put your code, scripts, or project files inside **your personal folder**.

### Step 4: Commit & Push

```bash
git add .
git commit -m "feat(go): add task 01 concurrent web scraper"
git push origin solution/language-username
```

### Step 5: Open a Pull Request (PR)

1. Go to the main repository on GitHub.
2. Click **`New Pull Request`**.
3. Select your branch and submit.
4. Describe whatyou built or ask specific questions if you need help with your code!

---

## 📜 Code Review & PR Rules

1. **Strict Personal Folders:** Put all your code ONLY inside your personal directory (`path/to/language/YOUR-USERNAME/`). Never touch or edit other students' files.
2. **Document Your Code:** Include a short `README.md` inside your personal folder explaining what your code does and how to run/compile it (e.g., `go run main.go` or `gcc -o app main.c`).
3. **No Bloatware:** Do NOT commit compiled binaries, `node_modules/`, `target/`, or temporary `.o` build files. Include a proper `.gitignore`.
4. **Language:** Keep PR titles, code comments, and documentation in English.

---

## 🌟 Contributors & Alumni

Every merged Pull Request gets automatically highlighted here. Keep coding and building your GitHub green grid!
