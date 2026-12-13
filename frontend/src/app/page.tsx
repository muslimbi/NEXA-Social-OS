"use client";
import { useMemo, useState } from "react";
import { Bell, Bookmark, Compass, Coins, Home, ImagePlus, MessageCircle, MoreHorizontal, Plus, Search, Send, Sparkles, Users, Video, Heart, Repeat2, Share2, SlidersHorizontal } from "lucide-react";

const topics = ["For you","Technology","AI","Business","Education","Food","Travel","Sports"];
const starter = [
 {id:1,name:"NEXA Product Team",handle:"@nexa",time:"12 min",category:"Technology",text:"A social network should put people in control of their feed. Choose the topics you care about, tune their weight, and switch to a chronological view whenever you want.",likes:"2.4k",comments:182,initials:"N",tone:"violet"},
 {id:2,name:"Ayesha Rahman",handle:"@ayesha.creates",time:"38 min",category:"AI",text:"One idea → a short script → captions → a vertical video. What would make this workflow genuinely useful for independent creators?",likes:"846",comments:64,initials:"AR",tone:"orange"},
 {id:3,name:"Build in Public",handle:"@buildinpublic",time:"1 hr",category:"Business",text:"A healthy creator economy rewards useful contributions—not button clicks. Quality, trust and transparent rules should come before rewards.",likes:"512",comments:39,initials:"B",tone:"blue"}
];
export default function HomePage(){
 const [topic,setTopic]=useState("For you"),[draft,setDraft]=useState(""),[posts,setPosts]=useState(starter),[liked,setLiked]=useState<number[]>([]),[saved,setSaved]=useState<number[]>([]);
 const visible=useMemo(()=>topic==="For you"?posts:posts.filter(p=>p.category===topic),[topic,posts]);
 function publish(){if(!draft.trim())return;setPosts([{id:Date.now(),name:"You",handle:"@you",time:"now",category:topic==="For you"?"Technology":topic,text:draft.trim(),likes:"0",comments:0,initials:"Y",tone:"violet"},...posts]);setDraft("");}
 return <main className="shell">
  <aside className="left"><div className="brand"><span className="brand-mark">N</span>NEXA</div>
   <nav className="nav"><a className="nav-item active"><Home/>Home</a><a className="nav-item"><Compass/>Explore</a><a className="nav-item"><Users/>Communities</a><a className="nav-item"><MessageCircle/>Messages</a><a className="nav-item"><Bell/>Notifications</a><a className="nav-item"><Bookmark/>Saved</a></nav>
   <button className="primary wide"><Plus/>Create post</button>
   <div className="wallet-card"><div className="wallet-head"><span>My NXT wallet</span><Coins/></div><strong>1,250 <small>NXT</small></strong><p>Utility credits · demo balance</p><button className="wallet-link">View wallet →</button></div>
   <div className="profile-mini"><div className="avatar violet">DI</div><div><b>Deen Islam</b><small>@deenislam</small></div><MoreHorizontal/></div>
  </aside>
  <section className="center"><header className="topbar"><div><h1>Home</h1><p>Your network, your interests.</p></div><div className="top-actions"><button className="icon-btn"><Search/></button><button className="icon-btn"><Bell/></button><div className="avatar violet">DI</div></div></header>
   <div className="feed-controls"><div className="tabs">{["For you","Following","Latest"].map(t=><button key={t} onClick={()=>setTopic(t==="For you"?t:"For you")} className={topic===t?"tab selected":"tab"}>{t}</button>)}</div><button className="filter-btn"><SlidersHorizontal/>Feed settings</button></div>
   <div className="category-row">{topics.map(t=><button key={t} onClick={()=>setTopic(t)} className={topic===t?"chip chosen":"chip"}>{t}</button>)}</div>
   <section className="composer"><div className="avatar violet">DI</div><div className="compose-main"><textarea value={draft} onChange={e=>setDraft(e.target.value)} placeholder="Share something with your community..." rows={2}/><div className="compose-bottom"><div className="compose-tools"><button><ImagePlus/>Photo</button><button><Video/>Video</button><button><Sparkles/>AI assist</button></div><button className="primary" onClick={publish} disabled={!draft.trim()}>Post <Send/></button></div></div></section>
   <div className="feed-label"><span>Curated for your interests</span><button><SlidersHorizontal/>Why this feed?</button></div>
   {visible.length===0&&<div className="empty">No posts in this topic yet. Try another category.</div>}
   {visible.map(p=><article className="post" key={p.id}><div className="post-head"><div className={"avatar "+p.tone}>{p.initials}</div><div className="post-author"><b>{p.name}</b><small>{p.handle} · {p.time} · <span>{p.category}</span></small></div><button className="more"><MoreHorizontal/></button></div><p className="post-text">{p.text}</p><div className="post-meta"><span>{p.likes} likes</span><span>{p.comments} comments</span></div><div className="post-actions"><button onClick={()=>setLiked(v=>v.includes(p.id)?v.filter(x=>x!==p.id):[...v,p.id])} className={liked.includes(p.id)?"reacted":""}><Heart/>Like</button><button><MessageCircle/>Comment</button><button><Repeat2/>Repost</button><button><Share2/>Share</button><button onClick={()=>setSaved(v=>v.includes(p.id)?v.filter(x=>x!==p.id):[...v,p.id])} className={saved.includes(p.id)?"reacted":""}><Bookmark/></button></div></article>)}
   <footer>NEXA Social OS · Preview build · Rewards are simulated in this demo.</footer>
  </section>
  <aside className="right"><div className="searchbox"><Search/><input placeholder="Search NEXA"/></div>
   <section className="side-card"><div className="side-title"><h3>Your interests</h3><button>Edit</button></div>{[["Artificial Intelligence","32%"],["Technology","28%"],["Business","18%"],["Education","12%"]].map(([n,v])=><div className="interest" key={n}><div><span>{n}</span><b>{v}</b></div><div className="bar"><i style={{width:v}}/></div></div>)}</section>
   <section className="side-card"><div className="side-title"><h3>Trending topics</h3><button>Explore</button></div>{[["#OpenSource","Technology · 12.8k posts"],["#CreatorEconomy","Business · 8.2k posts"],["#ResponsibleAI","AI · 5.4k posts"]].map(([tag,meta])=><div className="trend" key={tag}><b>{tag}</b><small>{meta}</small></div>)}</section>
   <section className="side-card promo"><span className="eyebrow">NEXA ECONOMY</span><h3>Contribution should matter.</h3><p>Earn quality-based reward credits. Spend utility credits on creator support and promotion.</p><button className="dark-btn">Explore token economy</button></section>
   <div className="right-foot">About · Guidelines · Privacy · Terms<br/>© 2026 NEXA</div>
  </aside>
 </main>;
}
