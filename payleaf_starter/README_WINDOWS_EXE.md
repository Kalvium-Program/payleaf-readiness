# Creating the no-Python Windows version

The Windows executable must be built on a Windows computer. This project includes a one-click build script.

## One-time build (instructor / course team)

1. Use a Windows 10/11 computer with Python installed. Python is needed only on this build computer, not on student laptops.
2. Extract the PayLeaf starter ZIP.
3. Double-click `build_windows.bat`.
4. Wait for the build to finish. The output will be `dist\PayLeaf.exe`.
5. Test `dist\PayLeaf.exe` on a Windows laptop that does not have Python installed.
6. Distribute only the tested `PayLeaf.exe` to students.

The build script creates a temporary build environment and packages the application and its HTML/CSS files into one executable.

## Student instructions

1. Download `PayLeaf.exe` from the course LMS.
2. Double-click it. If Windows SmartScreen displays a warning for this self-built, unsigned training app, students should proceed only if the file came from the official course LMS and the instructor has verified its checksum.
3. A browser should open at `http://127.0.0.1:5000`.
4. Keep the black console window open while using PayLeaf. Closing it stops the local app.
5. To stop PayLeaf, close the console window.

Students do not need Python, VS Code, or a terminal.

## Important notes

- This packaging script is for Windows. A separate build is required for macOS or Linux.
- The executable is a local training application. It binds to `127.0.0.1`; do not expose it to the internet.
- The SQLite database is created beside `PayLeaf.exe`. Students should keep the executable in a folder where they have write permission.
- This is not a production payment application. It contains simulated payments and demo credentials only.
- Before distributing widely, build and test the executable on a clean Windows machine, scan it with your institution's approved security tools, and distribute it through the official LMS.
