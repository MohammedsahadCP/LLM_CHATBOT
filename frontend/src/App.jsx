import { useState } from 'react'


function App() {
  const [question,setQuestion]=useState("");
  const [messages,setMessages]=useState([]);
  
  async function ask(){
    const response=await fetch(
      `http://127.0.0.1:8000/llm?que=${question}`
    );
    const data=await response.json();
    setMessages([
      ...messages,
      {role:"me",text:question},
      {role:"chat bot",text:data.response}
    ]);
    setQuestion("");
  }

return(
  <div style={{padding: 20}}>
      <h2>compound chat bot</h2>

      <div style={{minHeight:400}}>
        {messages.map((m,i)=>(
          <p key={i}>
            <b>{m.role}</b> {m.text}
          </p>
        ))}

      </div>
      

      <div>
      <input
      value={question}
      onChange={(e)=>setQuestion(e.target.value)}
      placeholder="Ask something"
      />

      <button onClick={ask}>ask</button>
      </div>

  </div>

);
}

export default App
