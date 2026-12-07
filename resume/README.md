# Resume source

`resume.html` is the source of `public/resume.pdf` (the Resume button). Regenerate with:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf=public/resume.pdf file://$PWD/resume/resume.html
```

It must stay on one A4 page.
