# Simple MVVM Demo

This project shows a minimal MVVM architecture using Python and HTML.

- `model.py`: stores the student data.
- `app.py`: serves the HTML page and a small JSON API.
- `index.html`: contains the View.
- `viewmodel.js`: contains the JavaScript ViewModel.

How MVVM works in this example:

- The **Model** is `StudentModel` in `model.py`.
- The **View** is the HTML page that students see in the browser.
- The **ViewModel** is the `StudentViewModel` class in `viewmodel.js`.
- The ViewModel loads data from Python, keeps page state in `this.students`, handles add/edit/delete actions, and redraws the page with `render()`.

Run it with:

```bash
python app.py
```

Then open `http://127.0.0.1:8001`.
