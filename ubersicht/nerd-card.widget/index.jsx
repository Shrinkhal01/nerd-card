// NERD - Übersicht desktop card
// Shows one interview question and the LeetCode problem of the day.
// All thinking happens in card.py. This file only draws, and sends your clicks.
// No AI, no account, nothing leaves the Mac.

import { run } from "uebersicht";

// Finds this repo wherever you cloned it. Übersicht reaches the card through a link
// (install-card.sh makes it), and `cd -P` follows that link back to the real folder.
const CARD =
  `W=nerd-card.widget; [ -d "$W" ] || W=.; ` +
  `REPO="$(cd -P "$W/../.." 2>/dev/null && pwd)"; ` +
  `/usr/bin/python3 "$REPO/card.py"`;

export const command = CARD;
export const refreshFrequency = 5 * 60 * 1000; // 5 minutes: a new day, or answers from the terminal

// Fourth card in the row, same size as the others. Colours: Ubuntu 22.04 and its terminal.
export const className = `
  top: calc(36vh - 8px);
  left: calc(0.9vw + 3 * (max(20.3vw, 300px) + 1.02vw));
  box-sizing: border-box;
  width: max(20.3vw, 300px);
  height: 400px;
  overflow: hidden;
  user-select: none;
  -webkit-user-select: none;
  border-radius: 4px;
  border: 1px solid #3A3A3A;
  background: #1E1E1E;
  color: #F2F2F2;
  font: 13px/1.4 Ubuntu, "Ubuntu Sans", -apple-system, "Helvetica Neue", Arial, sans-serif;

  [data-nerd-root] { height: 100%; display: flex; flex-direction: column; }

  .top { display: flex; align-items: center; gap: 10px; padding: 9px 14px; cursor: grab;
         background: #300A24; border-bottom: 1px solid #3A3A3A; }
  .top:active { cursor: grabbing; }
  .big { font: 700 26px/1 "Ubuntu Mono", "JetBrains Mono", Menlo, monospace; color: #E95420; }
  .big.done { color: #8AE234; }
  .title { font-weight: 700; font-size: 14px; }
  .label { color: #C5C5C5; font-size: 12px; }

  /* The question scrolls when it is long. The bottom fades only while there is more below. */
  .list { flex: 1; min-height: 0; overflow-y: auto; overflow-x: hidden; padding: 10px 14px;
          overscroll-behavior: contain; scrollbar-width: thin; }
  .list::-webkit-scrollbar { width: 6px; }
  .list::-webkit-scrollbar-track { background: transparent; }
  .list::-webkit-scrollbar-thumb { background: #3A3A3A; border-radius: 3px; }
  .list.more { -webkit-mask-image: linear-gradient(to bottom, #000 calc(100% - 18px), transparent); }

  .kind { font: 12px/1.4 "Ubuntu Mono", "JetBrains Mono", Menlo, monospace; color: #888888; }
  .kind b { color: #FF7E4D; font-weight: 700; }
  .question { margin-top: 4px; font-size: 14px; font-weight: 500; }
  .answer { margin-top: 8px; padding-top: 8px; border-top: 1px solid #3A3A3A; color: #C5C5C5; }
  .answer div { margin-bottom: 5px; }

  .problem { border-top: 1px solid #3A3A3A; padding: 8px 14px 10px; }
  .link { margin-top: 2px; color: #D58AE8; cursor: pointer; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .link:hover { text-decoration: underline; }
  .idea { margin-top: 4px; color: #C5C5C5; font-size: 12px; }

  .buttons { display: flex; gap: 8px; padding: 0 14px 10px; }
  .problem .buttons { padding: 6px 0 0; }
  /* On the right, away from "Show answer": a double-click there must not press "Got it" */
  .buttons.right { justify-content: flex-end; }
  .button { padding: 3px 12px; border: 1px solid #3A3A3A; border-radius: 3px; background: #2C2C2C;
            color: #F2F2F2; font-size: 12px; cursor: pointer; }
  .button:hover { border-color: #888888; }
  .button.main { background: #E95420; border-color: #E95420; color: #1A0802; font-weight: 700; }
  .button.main:hover { background: #F06A3A; }

  .topic { margin-top: 7px; font-size: 12px; }
  .topic span { float: right; color: #888888; font-family: "Ubuntu Mono", "JetBrains Mono", Menlo, monospace; }
  .track { height: 4px; margin-top: 3px; background: #3A3A3A; }
  .fill { height: 100%; background: #E95420; }

  .error { color: #FCE94F; }
  .foot { padding: 6px 14px 7px; border-top: 1px solid #3A3A3A; color: #888888; font-size: 11px; }
  .foot.new { color: #8AE234; }
  .grip { position: absolute; right: 5px; bottom: 5px; width: 9px; height: 9px; cursor: nwse-resize; opacity: 0.5;
          border-right: 2px solid #888888; border-bottom: 2px solid #888888; }
  .grip:hover { opacity: 1; }
`;

// ---------- what the card remembers ----------
// output:  the text that card.py printed
// open:    the id of the question whose answer you see
// idea:    the id of the problem whose idea you see
// saving:  true while a click is being saved

export const initialState = { output: "", open: null, idea: null, saving: false };

export const updateState = (event, previous) => {
  if (event.type === "SHOW_ANSWER") return { ...previous, open: event.id };
  if (event.type === "SHOW_IDEA") return { ...previous, idea: event.id };
  if (event.type === "SAVING") return { ...previous, saving: true };
  if (event.type === "SAVED") return { output: event.output, open: null, idea: null, saving: false };
  if (event.type === "NOT_SAVED") return { ...previous, output: JSON.stringify({ error: event.text }), saving: false };
  if (event.error) return { ...previous, output: JSON.stringify({ error: String(event.error) }) };
  return { ...previous, output: event.output };   // the command ran again
};

// key is "y" (got it) or "n" (forgot)
function answer(id, key, state, dispatch) {
  if (state.saving) return;
  dispatch({ type: "SAVING" });
  run(`${CARD} answer ${id} ${key}`)
    .then((output) => dispatch({ type: "SAVED", output: output }))
    .catch((error) => dispatch({ type: "NOT_SAVED", text: "Not saved. " + error }));
}

function openProblem(problem) {
  run(`open "${problem.link}"`);
}

// ---------- moving and resizing (same as the other cards, own saved place) ----------

const POSITION_KEY = "nerd-card-position";
const SIZE_KEY = "nerd-card-size";
const MIN_WIDTH = 260;
const MIN_HEIGHT = 400; // smaller, and the question would disappear

function load(key) {
  try {
    return JSON.parse(localStorage.getItem(key));
  } catch (e) {
    return null;
  }
}

function store(key, value) {
  try {
    localStorage.setItem(key, JSON.stringify(value));
  } catch (e) {}
}

function cardBox(element) {
  return element.closest("[data-nerd-root]").parentElement;
}

// Runs every time the card is drawn
function placeAtSavedSpot(root) {
  if (!root) return;
  const box = root.parentElement;
  const position = load(POSITION_KEY);
  const size = load(SIZE_KEY);
  if (position) {
    box.style.left = position.left + "px";
    box.style.top = position.top + "px";
  }
  if (size) {
    box.style.width = size.width + "px";
    box.style.height = size.height + "px";
  }
}

// Calls onMove(dx, dy) while the mouse moves, and onDrop() when you let go
function followMouse(event, onMove, onDrop) {
  event.preventDefault();
  event.stopPropagation();
  const startX = event.clientX;
  const startY = event.clientY;

  function move(e) {
    onMove(e.clientX - startX, e.clientY - startY);
  }
  function drop() {
    window.removeEventListener("mousemove", move);
    window.removeEventListener("mouseup", drop);
    onDrop();
  }
  window.addEventListener("mousemove", move);
  window.addEventListener("mouseup", drop);
}

// The card you touch comes to the front
function bringToFront(box) {
  box.style.zIndex = String(Math.floor(Date.now() / 1000) % 1000000);
}

function startDrag(event) {
  const box = cardBox(event.currentTarget);
  const start = box.getBoundingClientRect();
  bringToFront(box);
  followMouse(
    event,
    (dx, dy) => {
      box.style.left = start.left + dx + "px";
      box.style.top = start.top + dy + "px";
    },
    () => {
      const end = box.getBoundingClientRect();
      const moved = end.left !== start.left || end.top !== start.top;
      if (moved) store(POSITION_KEY, { left: Math.round(end.left), top: Math.round(end.top) });
    }
  );
}

function startResize(event) {
  const box = cardBox(event.currentTarget);
  const start = box.getBoundingClientRect();
  bringToFront(box);
  followMouse(
    event,
    (dx, dy) => {
      box.style.width = Math.max(MIN_WIDTH, start.width + dx) + "px";
      box.style.height = Math.max(MIN_HEIGHT, start.height + dy) + "px";
      updateFade(box.querySelector(".list"));
    },
    () => {
      const end = box.getBoundingClientRect();
      store(SIZE_KEY, { width: Math.round(end.width), height: Math.round(end.height) });
    }
  );
}

function resetPlace(event) {
  try {
    localStorage.removeItem(POSITION_KEY);
    localStorage.removeItem(SIZE_KEY);
  } catch (e) {}
  const box = cardBox(event.currentTarget);
  box.style.left = box.style.top = box.style.width = box.style.height = "";
}

function updateFade(list) {
  if (!list) return;
  const more = list.scrollTop + list.clientHeight < list.scrollHeight - 2;
  list.classList.toggle("more", more);
}

// ---------- the parts of the card ----------

function Top({ big, done, label }) {
  return (
    <div className="top" onMouseDown={startDrag} onDoubleClick={resetPlace} title="Drag to move. Double-click to reset.">
      <div className={done ? "big done" : "big"}>{big}</div>
      <div>
        <div className="title">NERD</div>
        <div className="label">{label}</div>
      </div>
    </div>
  );
}

// A new key makes a new list: it starts at the top, and checks again if it needs the fade
function Question({ question, isOpen, openIdea }) {
  return (
    <div className="list" key={question.id + isOpen + openIdea} ref={updateFade} onScroll={(e) => updateFade(e.currentTarget)}>
      <div className="kind"><b>EXPLAIN</b> {question.topic}</div>
      <div className="question">{question.question}</div>
      {isOpen && (
        <div className="answer">
          {question.answer.split("\n").map((line, number) => <div key={number}>{line}</div>)}
        </div>
      )}
    </div>
  );
}

function Topics({ topics }) {
  return (
    <div className="list" ref={updateFade} onScroll={(e) => updateFade(e.currentTarget)}>
      <div className="kind"><b>SEEN</b> so far</div>
      {topics.map((topic) => (
        <div className="topic" key={topic.name}>
          {topic.name}<span>{topic.seen} of {topic.all}</span>
          <div className="track"><div className="fill" style={{ width: (100 * topic.seen) / (topic.all || 1) + "%" }} /></div>
        </div>
      ))}
    </div>
  );
}

// The idea button is the last one: when it disappears, no other button moves under the mouse
function Problem({ kind, problem, ideaIsOpen, showIdea, children }) {
  return (
    <div className="problem">
      <div className="kind"><b>{kind}</b> {problem.topic}, {problem.level}</div>
      <div className="link" onClick={() => openProblem(problem)} title="Open in the browser">
        LC {problem.number}: {problem.title}
      </div>
      {ideaIsOpen && <div className="idea">{problem.idea}</div>}
      <div className="buttons">
        {children}
        {problem.idea && !ideaIsOpen && <div className="button" onClick={showIdea}>Idea</div>}
      </div>
    </div>
  );
}

// ---------- the whole card ----------

export const render = (state, dispatch) => {
  let data = null;
  try {
    data = JSON.parse(state.output);
  } catch (e) {
    data = { error: state.output ? "I cannot read this: " + state.output : "Starting..." };
  }

  if (data.error) {
    return (
      <div data-nerd-root ref={placeAtSavedSpot}>
        <Top big="!" label="needs your help" />
        <div className="list"><div className="error">{data.error}</div></div>
      </div>
    );
  }

  const { question, redo, streak } = data;
  const newProblem = data.new;
  const isOpen = question !== null && state.open === question.id;
  const done = data.left === 0;
  const days = streak === 1 ? "1 day in a row" : streak + " days in a row";
  const save = (item, key) => () => answer(item.id, key, state, dispatch);

  const showIdea = (problem) => () => dispatch({ type: "SHOW_IDEA", id: problem.id });

  let hint = "More questions: type nerd more in the terminal.";
  if (question) hint = isOpen ? "Did you say the same?" : "Say your answer aloud first.";

  return (
    <div data-nerd-root ref={placeAtSavedSpot}>
      <Top big={done ? "✓" : data.left} done={done} label={(done ? "done for today, " : "left today, ") + days} />

      {question && <Question question={question} isOpen={isOpen} openIdea={state.idea} />}
      {question && !isOpen && (
        <div className="buttons">
          <div className="button main" onClick={() => dispatch({ type: "SHOW_ANSWER", id: question.id })}>Show answer</div>
        </div>
      )}
      {question && isOpen && (
        <div className="buttons right">
          <div className="button" onClick={save(question, "n")}>Forgot</div>
          <div className="button main" onClick={save(question, "y")}>Got it</div>
        </div>
      )}
      {!question && <Topics topics={data.topics} />}

      {/* While you read an answer, the problems step aside to give it room */}
      {redo && !isOpen && (
        <Problem kind="REDO" problem={redo} ideaIsOpen={state.idea === redo.id} showIdea={showIdea(redo)}>
          <div className="button" onClick={save(redo, "y")}>Got it</div>
          <div className="button" onClick={save(redo, "n")}>Forgot</div>
        </Problem>
      )}
      {newProblem && !isOpen && (
        <Problem kind="NEW" problem={newProblem} ideaIsOpen={state.idea === newProblem.id} showIdea={showIdea(newProblem)}>
          <div className="button" onClick={save(newProblem, "y")}>Solved</div>
        </Problem>
      )}

      <div className={data.message && !isOpen ? "foot new" : "foot"}>{(!isOpen && data.message) || hint}</div>
      <div className="grip" onMouseDown={startResize} title="Drag to resize" />
    </div>
  );
};
