# Sprint 3.2: Classifier setup and handoff

This build is based on Joseph's `ATW306 curent.zip`. It keeps his request,
suggestions and confirmation screens, ticket storage, validation messages,
database error handling and `test_ticket_storage.py`.

**Proposed contract:** A non-blank description in; one of `ACCOUNT`,
`SOFTWARE`, `NETWORK` or `AUDIO` out. ACCOUNT covers sign-in and account access;
SOFTWARE covers app installation, updates and crashes; NETWORK covers
connectivity; AUDIO covers sound and microphones. Flask rejects descriptions
over 5,000 characters and preserves the accepted text when storing it.
The server computes the category on suggestion and escalation; keep the model
and mode fixed when checking both steps.

## Windows setup

In VS Code, open the folder containing `app.py` and select **Command Prompt**
as the terminal. Run:

```cmd
py -3.13 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe init_db.py
.venv\Scripts\python.exe -m unittest discover -s tests -v
.venv\Scripts\python.exe -m flask --app app run
```

Open http://127.0.0.1:5000. Try a headset issue and confirm that the category
shows before you click **Escalate to IT Support**. The baseline is the default.
Each distinct keyword or phrase scores once; the highest score wins.
A positive tie follows NETWORK → ACCOUNT → AUDIO → SOFTWARE; zero matches
return SOFTWARE. Rules were prepared without the held-out data.

Joseph's six storage checks can also be run in this fresh copy:

```cmd
.venv\Scripts\python.exe -m unittest test_ticket_storage -v
```

That suite writes a ticket to the local database. The classifier tests use a
temporary database and a small synthetic training fixture.

## Train and enable AI mode

Get Wei-Chi's approved **training** split and save it as `data/train.csv`.
Use the UTF-8 CSV header `description,category` and the four labels above.
Keep the held-out evaluation CSV separate. Stop Flask with Ctrl+C and run:

```cmd
.venv\Scripts\python.exe train_classifier.py data\train.csv
set "PORTAL_CLASSIFIER=ai"
.venv\Scripts\python.exe -m flask --app app run
```

The trainer fits TF-IDF (unigrams and bigrams) and logistic regression together,
then prints the input checksum, per-category counts and scikit-learn version.
Keep that output as evidence. The local `instance/classifier.joblib` file is
ignored by Git. Load only a model produced by the team's training run. If
loading or prediction fails, Flask logs the cause and uses the baseline.
Set `PORTAL_CLASSIFIER=keyword` and restart to select the baseline explicitly.

Joseph can use `ai_classify(model, description)` and
`keyword_classify(description)` for Sprint 3.3. Direct AI predictions do not
fall back to keyword output, so the comparison measures two distinct methods.
Freeze the training data and code before evaluating the same 40 held-out
requests. No official team dataset or trained model is included.

Open a Sprint 3.2 PR from the agreed team base, link it in Planner, and record
Joseph's feedback after his review. This package does not mark the review as
complete.
