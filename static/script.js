// // // // // const chatBox = document.getElementById("chat-box");
// // // // // const userInput = document.getElementById("user-input");
// // // // //
// // // // // function appendMessage(message, sender) {
// // // // //     const msgDiv = document.createElement("div");
// // // // //     msgDiv.classList.add("chat-message", sender);
// // // // //     const contentDiv = document.createElement("div");
// // // // //     contentDiv.classList.add("message");
// // // // //     contentDiv.innerText = message;
// // // // //     msgDiv.appendChild(contentDiv);
// // // // //     chatBox.appendChild(msgDiv);
// // // // //     chatBox.scrollTop = chatBox.scrollHeight;
// // // // // }
// // // // //
// // // // // async function sendMessage() {
// // // // //     const question = userInput.value.trim();
// // // // //     if (!question) return;
// // // // //     appendMessage(question, "user");
// // // // //     userInput.value = "";
// // // // //
// // // // //     try {
// // // // //         const res = await fetch("/ask", {
// // // // //             method: "POST",
// // // // //             headers: { "Content-Type": "application/json" },
// // // // //             body: JSON.stringify({ question })
// // // // //         });
// // // // //         const data = await res.json();
// // // // //         appendMessage(data.answer, "bot");
// // // // //     } catch (err) {
// // // // //         appendMessage("Error connecting to server.", "bot");
// // // // //     }
// // // // // }
// // // // //
// // // // // // Enter key support
// // // // // userInput.addEventListener("keypress", function(e) {
// // // // //     if (e.key === "Enter") sendMessage();
// // // // // });
// // // // let session_id = null;
// // // //
// // // // function add(role, text) {
// // // //   const div = document.createElement("div");
// // // //   div.className = "msg " + role;
// // // //   div.innerHTML = `<span>${text}</span>`;
// // // //   document.getElementById("messages").appendChild(div);
// // // // }
// // // //
// // // // async function upload() {
// // // //   const files = document.getElementById("files").files;
// // // //   const form = new FormData();
// // // //   for (let f of files) form.append("files", f);
// // // //
// // // //   const res = await fetch("/upload", { method: "POST", body: form });
// // // //   const data = await res.json();
// // // //   document.getElementById("uploadStatus").innerText = data.message;
// // // // }
// // // //
// // // // async function send() {
// // // //   const q = document.getElementById("question").value;
// // // //   add("user", q);
// // // //
// // // //   const form = new FormData();
// // // //   form.append("question", q);
// // // //   if (session_id) form.append("session_id", session_id);
// // // //
// // // //   const res = await fetch("/ask", { method: "POST", body: form });
// // // //   const data = await res.json();
// // // //
// // // //   session_id = data.session_id;
// // // //   add("bot", data.answer);
// // // //   document.getElementById("question").value = "";
// // // // }
// // //
// // // let session_id = null;
// // //
// // // function add(role, text) {
// // //   const div = document.createElement("div");
// // //   div.className = "msg " + role;
// // //   div.innerHTML = `<span>${text}</span>`;
// // //   document.getElementById("messages").appendChild(div);
// // //   return div.querySelector("span");
// // // }
// // //
// // // async function upload() {
// // //   const form = new FormData();
// // //   for (let f of files.files) form.append("files", f);
// // //   form.append("urls", urls.value);
// // //
// // //   const res = await fetch("/upload", { method:"POST", body:form });
// // //   const data = await res.json();
// // //   status.innerText = data.message;
// // // }
// // //
// // // async function send() {
// // //   const q = document.getElementById("q").value;
// // //   add("user", q);
// // //
// // //   const botSpan = add("bot", "");
// // //
// // //   const form = new FormData();
// // //   form.append("question", q);
// // //   if (session_id) form.append("session_id", session_id);
// // //
// // //   const res = await fetch("/ask", { method:"POST", body:form });
// // //   const reader = res.body.getReader();
// // //
// // //   while (true) {
// // //     const { value, done } = await reader.read();
// // //     if (done) break;
// // //     botSpan.textContent += new TextDecoder().decode(value);
// // //   }
// // //
// // //   document.getElementById("q").value = "";
// // // }
// //
// //
// // async function uploadFiles() {
// //     const files = document.getElementById("fileInput").files;
// //     const form = new FormData();
// //     for (let f of files) form.append("files", f);
// //
// //     document.getElementById("status").innerText = "Uploading...";
// //
// //     const res = await fetch("/upload", { method:"POST", body:form });
// //     const data = await res.json();
// //
// //     document.getElementById("status").innerText =
// //         data.status === "success" ? "✅ " + data.message : "❌ " + data.message;
// // }
// //
// // async function send() {
// //     const input = document.getElementById("question");
// //     const q = input.value;
// //     if (!q) return;
// //
// //     addMsg("user", q);
// //     input.value = "";
// //
// //     const res = await fetch("/ask", {
// //         method:"POST",
// //         headers:{ "Content-Type":"application/json" },
// //         body:JSON.stringify({ question:q })
// //     });
// //
// //     const data = await res.json();
// //     addMsg("bot", data.answer);
// // }
// //
// // function addMsg(role, text) {
// //     const div = document.createElement("div");
// //     div.className = "message " + role;
// //     div.innerText = text;
// //     document.getElementById("chat").appendChild(div);
// // }
//
// async function uploadFiles() {
//     const files = document.getElementById("fileInput").files;
//     const form = new FormData();
//
//     for (let f of files) form.append("files", f);
//
//     document.getElementById("status").innerText = "Uploading...";
//
//     const res = await fetch("/upload", { method: "POST", body: form });
//     const data = await res.json();
//
//     document.getElementById("status").innerText =
//         data.status === "success" ? "✅ " + data.message : "❌ Upload failed";
// }
//
// async function send() {
//     const input = document.getElementById("question");
//     const q = input.value.trim();
//     if (!q) return;
//
//     addMsg("user", q);
//     input.value = "";
//
//     const res = await fetch("/ask", {
//         method: "POST",
//         headers: { "Content-Type": "application/json" },
//         body: JSON.stringify({ question: q })
//     });
//
//     const data = await res.json();
//     addMsg("bot", data.answer);
// }
//
// function addMsg(role, text) {
//     const div = document.createElement("div");
//     div.className = "msg " + role;
//     div.innerText = text;
//     document.getElementById("chat").appendChild(div);
// }

// async function uploadFiles() {
//     const files = document.getElementById("fileInput").files;
//     if (files.length === 0) {
//         document.getElementById("status").innerText = "Please select files";
//         return;
//     }
//
//     const form = new FormData();
//     for (let f of files) {
//         form.append("files", f);
//     }
//
//     document.getElementById("status").innerText = "Uploading...";
//
//     try {
//         const res = await fetch("/upload", {
//             method: "POST",
//             body: form
//         });
//
//         const data = await res.json();
//
//         if (data.status === "success") {
//             document.getElementById("status").innerText = "✅ " + data.message;
//         } else {
//             document.getElementById("status").innerText = "❌ Upload failed";
//         }
//
//     } catch (err) {
//         document.getElementById("status").innerText = "❌ Server error";
//     }
// }

async function uploadFiles() {
    const files = document.getElementById("fileInput").files;
    const status = document.getElementById("status");

    if (files.length === 0) {
        status.innerText = "Please select files";
        return;
    }

    const form = new FormData();
    for (let f of files) form.append("files", f);

    status.innerText = "Uploading...";

    const res = await fetch("/upload", { method: "POST", body: form });
    const data = await res.json();

    if (data.status === "success") {
        for (let f of files) {
            const p = document.createElement("p");
            p.innerText = `📄 ${f.name} uploaded successfully`;
            status.appendChild(p);
        }
    } else {
        status.innerText = "❌ Upload failed";
    }
}


async function send() {
    const input = document.getElementById("question");
    const q = input.value.trim();
    if (!q) return;

    addMsg("user", q);
    input.value = "";

    try {
        const res = await fetch("/ask", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ question: q })
        });

        const data = await res.json();
        addMsg("bot", data.answer);

    } catch (err) {
        addMsg("bot", "Error connecting to server");
    }
}

function addMsg(role, text) {
    const div = document.createElement("div");
    div.className = "msg " + role;
    div.innerText = text;
    document.getElementById("chat").appendChild(div);
}
