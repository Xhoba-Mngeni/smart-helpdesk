const apiBase = "";
function getToken(){return localStorage.getItem("token")||""}
function setToken(t){localStorage.setItem("token",t)}
function setRole(r){localStorage.setItem("role",r)}
function getRole(){return localStorage.getItem("role")||""}
async function api(path,method="GET",body=null){
  const headers={"Content-Type":"application/json"};
  const token=getToken(); if(token) headers["Authorization"]="Bearer "+token;
  const res=await fetch(apiBase+path,{method,headers,body:body?JSON.stringify(body):null});
  if(!res.ok) throw new Error(await res.text());
  return res.json();
}
function qs(id){return document.getElementById(id)}
async function handleLogin(){
  const u=qs("username").value.trim(); const p=qs("password").value.trim();
  try{
    const data=await api("/auth/login","POST",{username:u,password:p});
    setToken(data.access_token); setRole(data.role);
    if(data.role==="admin") location.href="/admin"; else location.href="/";
  }catch(e){alert("Invalid credentials")}
}
async function submitTicket(){
  const title=qs("title").value.trim();
  const description=qs("description").value.trim();
  if(title.length<3||description.length<10){alert("Please provide valid input");return}
  try{
    const t=await api("/tickets","POST",{title,description});
    renderMyTickets();
    qs("title").value=""; qs("description").value="";
  }catch(e){if(e.message.includes("401")) location.href="/login"}
}
function pill(cls,text){return `<span class="pill ${cls}">${text}</span>`}
function priorityPill(p){if(p==="High")return pill("danger","High"); if(p==="Medium")return pill("warn","Medium"); return pill("success","Low")}
function statusPill(s){ if(s==="Open")return pill("danger","Open"); if(s==="In Progress")return pill("warn","In Progress"); return pill("success","Resolved")}
function ticketHTML(t){return `<div class="ticket"><div class="meta">${priorityPill(t.priority||"Medium")} ${statusPill(t.status)}</div><div><strong>${t.title}</strong></div><div>${t.description}</div><div class="meta"><span class="pill">${t.ai_suggestion||""}</span></div></div>`}
async function renderMyTickets(){
  try{
    const list=await api("/tickets/me","GET");
    qs("myTickets").innerHTML=list.map(ticketHTML).join("")||"<div class='pill'>No tickets yet</div>";
  }catch(e){if(e.message.includes("401")) location.href="/login"}
}
async function renderAdminTickets(){
  const p=qs("filterPriority").value||""; const s=qs("filterStatus").value||"";
  const qp=new URLSearchParams(); if(p) qp.set("priority",p); if(s) qp.set("status",s);
  try{
    const list=await api("/tickets?"+qp.toString(),"GET");
    qs("adminTickets").innerHTML=list.map(t=>`<div class="ticket"><div class="meta">${priorityPill(t.priority||"Medium")} ${statusPill(t.status)}</div><div><strong>${t.title}</strong></div><div>${t.description}</div><div class="meta"><span class="pill">${t.ai_suggestion||""}</span></div><div class="row"><select id="status-${t.id}" class="input"><option>Open</option><option>In Progress</option><option>Resolved</option></select><button class="btn" onclick="updateStatus('${t.id}')">Update</button></div></div>`).join("")||"<div class='pill'>No tickets</div>";
  }catch(e){if(e.message.includes("401")) location.href="/login"}
}
async function updateStatus(id){
  const sel=qs("status-"+id); const status=sel.value;
  try{await api("/tickets/"+id+"/status","PATCH",{status}); renderAdminTickets()}catch(e){alert("Update failed")}
}
function ensureAuth(page){
  const token=getToken();
  const role=getRole();
  if(!token){
    if(page!=="login") location.href="/login";
    return;
  }
  if(page==="admin" && role!=="admin"){
    location.href="/";
    return;
  }
  if(page==="client" && role==="admin"){
    location.href="/admin";
    return;
  }
}
function logout(){ localStorage.removeItem("token"); localStorage.removeItem("role"); location.href="/login" }
function init(){
  const page=document.body.dataset.page;
  if(page==="login"){qs("loginBtn").onclick=handleLogin}
  if(page==="index"){
    ensureAuth("client");
    qs("submitBtn").onclick=submitTicket;
    const al=qs("adminLink"); if(al){ if(getRole()!=="admin") al.classList.add("hidden") }
    const lo=qs("logoutBtn"); if(lo){ lo.onclick=logout }
    renderMyTickets()
  }
  if(page==="admin"){
    ensureAuth("admin");
    const lo=qs("logoutBtn"); if(lo){ lo.onclick=logout }
    qs("filterPriority").onchange=renderAdminTickets; qs("filterStatus").onchange=renderAdminTickets; renderAdminTickets()
  }
}
document.addEventListener("DOMContentLoaded",init);
