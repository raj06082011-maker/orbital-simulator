# Work Log

## 2026-12-19
*(Written later, on 12/24, from my engineering notebook.)*

**Goal:** Install my free tools and prove they work before starting the project.

**What I did:**
- Chose the Orbital Mechanics Simulator from my 7-project plan, and scoped it to a Mini version I can finish.
- Installed Python 3.15.3 (with "Add python.exe to PATH" checked).
- Installed NumPy 2.5.5 and Matplotlib 3.11.2 with pip.
- Installed VS Code 1.151.1 and the Python extension from Microsoft.
- Made the folder Raj's Passion Projects\orbital-simulator on my Desktop.
- Created and ran test.py (a 4-line script that plots a line).

**Results:** python --version printed Python 3.15.3. test.py opened a graph window with a straight diagonal line, so all my tools work together.

**Problems:**
- The first pip install stopped with "Operation cancelled by user" at 4/11. I ran the same command again without touching the window and it finished.
- I first named the folder with a space ("orbital simulator"), then renamed it orbital-simulator.
- I was not sure Visual Studio and VS Code were different programs. I used VS Code.

**Next:** Install Git and set up a GitHub repo.

**Time:** 2 hours

## 2026-12-21
*(Written later, on 12/24, from my engineering notebook.)*

**Goal:** Install Git.

**What I did:**
- Downloaded Git for Windows (x64 setup, version 2.56.1) from git-scm.com.
- Chose Visual Studio Code as Git's default editor instead of Vim, and set the initial branch name to main.
- Kept the recommended PATH option and Git Credential Manager (it signs me in to GitHub through my browser).

**Results:** The install finished. I confirmed it on 12/23 with git --version.

**Problems:** The editor list had many similar options (Notepad++, VS Code, VS Code Insiders). I picked plain "Visual Studio Code."

**Next:** Tell Git my name and email, then create the GitHub repo.

**Time:** About 1.5 hours total for 12/21 and 12/23 together.

## 2026-12-23
*(Written later, on 12/24, from my engineering notebook.)*

**Goal:** Tell Git who I am, create my GitHub repo, and make my first commit and push.

**What I did:**
- Set my name and email with git config.
- Created an empty public repo called orbital-simulator on GitHub (no README, .gitignore or license).
- Ran git init, git add, git commit, git branch -M main, git remote add origin and git push.
- Signed in to GitHub through my browser when the push asked.

**Results:** My first commit is 7e923d2, "Add setup test script." The repo page shows test.py.

**Problems:**
- I pasted two config lines at once and the terminal showed >>. I ran them one at a time.
- I typed git branch -M mai by mistake and fixed it by running git branch -M main.
- The push paused until I finished GitHub's sign-in and email "Confirm access" check in my browser.

**Next:** Make the project folders (code, data, notes, results) and write the equations note.

**Time:** Included in the 1.5 hours above.

## 2026-12-24

**Goal:** Check the four orbit equations with real numbers in Python, document them in an equations note, and save the work to GitHub.

**What I did:**
- Made the project folders inside orbital-simulator (code, data, notes, results) and created notes/log.md and notes/equations.md.
- Wrote a rough draft on paper. Page 1 is a chart of symbols (a, mu, r, r vector, v, T, pi, E) with names, units and math signs. Page 2 explains gravity's pull, circular orbit speed, orbital period and energy per unit mass.
- Completed code/check_numbers.py for a 400 km orbit (r = 6,771,000 m).
- Checked Earth's gravity strength (mu) and mean radius. The NASA Earth Fact Sheet lists GM as 0.39860 x 10^6 km^3/s^2 and the volumetric mean radius as 6371.000 km. Converting units (1 km^3 = 10^9 m^3) gives 3.986 x 10^14 m^3/s^2. NASA JPL gives a more exact value of 398600.435507 km^3/s^2.
- Typed notes/equations.md in Markdown: the four equations with symbols, units and explanations, a constants and sources table, a rounding note, a limitation note and my test targets.
- Committed and pushed to GitHub (commit 226fb81, 3 files changed, 88 insertions).
- Updated my engineering notebook with entries on Git, GitHub, the project folders and my equation notes.

**Results (from check_numbers.py):**
- Gravity's pull: 8.69 m/s^2
- Circular orbit speed: 7672.6 m/s
- Orbital period: 5544.9 s (92.4 minutes)
- Energy per kg: -2.943e7 J/kg

These agree with my test targets (about 8.7, 7,670, 5,545 and -2.94 x 10^7), so I found no arithmetic or unit mistakes.

**Problems:**
- My notebook showed I had not checked the 400 km numbers in code. I fixed this with check_numbers.py.
- I typed in the terminal when I meant to type in equations.md. I clicked inside the file before pasting.
- I tried to edit the Markdown preview, which is read-only. I switched back to the text editor.
- Some tabs had unsaved changes (white dot). I saved with Ctrl + S before committing.

**Limitations:**
- My code uses a rounded mu (3.986e14). It differs from the JPL value by about 0.0001%, too small to change these results.
- I treat Earth as a sphere with the mean radius (6,371 km). This will matter when I compare with the ISS.

**What I learned:**
- Markdown basics: # for headings, | for tables, ** for bold.
- How to use math.sqrt, math.pi and ** in Python.
- Why every number needs a unit and a source.

**Next:** Start the Euler simulator in code/orbit.py: a function for gravity's acceleration, a loop that updates position and velocity, and a plot of the orbit. With basic Euler steps, I expect the orbit to slowly spiral outward, and I want to study that error.

**Time:** 2 hours 45 minutes (45 minutes on folders, 2 hours on equations and the number check)
