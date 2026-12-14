# Resume sources

`build.py` generates three one-page A4 resumes with headless Chrome:

| File | For |
|---|---|
| `pdf/Shafquat_Majid_Resume_Flutter.pdf` | Flutter and FlutterFlow roles |
| `pdf/Shafquat_Majid_Resume_Python_AI.pdf` | Backend, Python and AI roles |
| `pdf/Shafquat_Majid_Resume_Portfolio.pdf` | The portfolio site (copied to `public/resume.pdf`, the Resume button) |

```bash
python3 resume/build.py
cp resume/pdf/Shafquat_Majid_Resume_Portfolio.pdf public/resume.pdf
```

Each must stay on one page; the script prints the page count.
