// script.js - frontend logic (simple)
function $(id){ return document.getElementById(id); }

function go(page){
  document.querySelectorAll('.menu-btn').forEach(b=>b.classList.remove('active'));
  event.target.classList.add('active');
  document.querySelectorAll('.page').forEach(p=>p.classList.remove('active'));
  $('page-'+page).classList.add('active');
  // load data when switching
  if(page === 'health') loadHealth();
  if(page === 'todo') loadTodos();
  if(page === 'notes') loadNotes();
  if(page === 'habits') loadHabits();
}

// Chat
async function sendChat(){
  const input = $('chatInput');
  const text = input.value.trim(); if(!text) return;
  addChat(text, true); input.value = '';
  const res = await fetch('/chat', {
    method:'POST', headers: {'Content-Type':'application/json'},
    body: JSON.stringify({ user_id: 'me', message: text })
  });
  const j = await res.json();
  addChat(j.reply || j.error || 'No reply', false);
}
function addChat(text, isUser){
  const box = $('chatWindow');
  const d = document.createElement('div');
  d.className = isUser ? 'msg-user':'msg-bot';
  d.innerText = text;
  box.appendChild(d);
  box.scrollTop = box.scrollHeight;
}

// Health
async function saveHealth(){
  const entry = { steps: Number($('steps').value||0), water: Number($('water').value||0), sleep: Number($('sleep').value||0), mood: $('mood').value };
  await fetch('/health/add', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(entry) });
  loadHealth();
}
async function loadHealth(){
  const res = await fetch('/health/data');
  const j = await res.json();
  $('healthData').innerText = JSON.stringify(j, null, 2);
}

// TODO
async function addTodo(){
  const text = $('todoText').value.trim(); if(!text) return;
  await fetch('/todo/add', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({text}) });
  $('todoText').value = '';
  loadTodos();
}
async function loadTodos(){
  const res = await fetch('/todo/list');
  const j = await res.json();
  const out = $('todoList'); out.innerHTML = '';
  j.forEach(t=>{
    const div = document.createElement('div'); div.className = 'todo-item';
    const cb = document.createElement('input'); cb.type='checkbox'; cb.checked = t.done;
    cb.onchange = async ()=>{ await fetch('/todo/toggle', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({id:t.id})}); loadTodos(); };
    const span = document.createElement('div'); span.className = 'text'; span.innerText = t.text; if(t.done) span.classList.add('done');
    const del = document.createElement('button'); del.className='small'; del.innerText='Delete'; del.onclick = async ()=>{ await fetch('/todo/delete', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({id:t.id})}); loadTodos(); };
    div.appendChild(cb); div.appendChild(span); div.appendChild(del);
    out.appendChild(div);
  });
}

// Notes
async function addNote(){
  const title = $('noteTitle').value || 'Untitled';
  const body = $('noteBody').value || '';
  await fetch('/notes/add', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({title, body}) });
  $('noteTitle').value=''; $('noteBody').value=''; loadNotes();
}
async function loadNotes(){
  const res = await fetch('/notes/list'); const j = await res.json();
  const out = $('notesList'); out.innerHTML = '';
  j.forEach(n=>{
    const div = document.createElement('div'); div.className='card';
    const h = document.createElement('h3'); h.innerText = n.title;
    const p = document.createElement('pre'); p.innerText = n.body;
    const del = document.createElement('button'); del.className='small'; del.innerText='Delete'; del.onclick = async ()=>{ await fetch('/notes/delete', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({id:n.id})}); loadNotes(); };
    div.appendChild(h); div.appendChild(p); div.appendChild(del);
    out.appendChild(div);
  });
}

// Habits
async function addHabit(){
  const name = $('habitName').value.trim(); if(!name) return;
  await fetch('/habits/add', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({name}) });
  $('habitName').value=''; loadHabits();
}
async function loadHabits(){
  const res = await fetch('/habits/list'); const j = await res.json();
  const out = $('habitsList'); out.innerHTML = '';
  j.forEach(h=>{
    const div = document.createElement('div'); div.className='todo-item';
    const name = document.createElement('div'); name.innerText = `${h.name} (streak: ${h.streak})`;
    const tick = document.createElement('button'); tick.className='small'; tick.innerText='Tick'; tick.onclick = async ()=>{ await fetch('/habits/tick', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({id:h.id})}); loadHabits(); };
    div.appendChild(name); div.appendChild(tick);
    out.appendChild(div);
  });
}

// initial
go('chat');
