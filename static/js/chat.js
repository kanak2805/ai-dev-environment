
// ======================================================
// GLOBALS
// ======================================================

let chats = [];

let currentChat = {
    title: "New Chat",
    messages: []
};

// ======================================================
// SEND MESSAGE
// ======================================================

async function sendMessage() {

    const input = document.getElementById("message");
    const message = input.value.trim();

    if (!message) return;

    hideWelcome();

    addMessage(message, "user");
    saveChatMessage(message, "user");

    input.value = "";

    showTyping();

    try {

        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        const data = await response.json();

        removeTyping();

        addMessage(
            data.answer || "No response received.",
            "assistant"
        );

        saveChatMessage(
            data.answer,
            "assistant"
        );

        updateAnalytics(
            data.metadata || {}
        );

    }
    catch (error) {

        removeTyping();

        addMessage(
            "⚠️ Something went wrong.",
            "assistant"
        );

        console.error(error);
    }
}

// ======================================================
// ADD MESSAGE
// ======================================================

function addMessage(text, role) {

    const messages =
        document.getElementById("messages");

    const div =
        document.createElement("div");

    div.className =
        `message ${role}`;

    const title =
        role === "user"
        ? "🧑 You"
        : "🤖 Enterprise AI";

    if (role === "assistant") {

        div.innerHTML = `
            <div class="message-role">
                ${title}
            </div>
            ${marked.parse(text)}
        `;

        div.querySelectorAll("pre code")
            .forEach((block) => {

                hljs.highlightElement(block);

            });

    } else {

        div.innerHTML = `
            <div class="message-role">
                ${title}
            </div>
            ${text}
        `;
    }

    messages.appendChild(div);

    scrollToBottom();
}

// show selected file

function showSelectedFiles() {

    const input =
        document.getElementById(
            "pdfUpload"
        );

    const display =
        document.getElementById(
            "selectedFile"
        );

    if (!input.files.length) {

        display.innerText =
            "No files selected";

        return;
    }

    const names =
        Array.from(input.files)
        .map(file => file.name)
        .join(", ");

    display.innerText = names;
}

// ======================================================
// SCROLL
// ======================================================

function scrollToBottom() {

    const messages =
        document.getElementById("messages");

    messages.scrollTop =
        messages.scrollHeight;
}

// ======================================================
// TYPING INDICATOR
// ======================================================

function showTyping() {

    const messages =
        document.getElementById("messages");

    const div =
        document.createElement("div");

    div.className =
        "message assistant";

    div.id = "typing";

    div.innerHTML = `
        <div class="typing">
            <span></span>
            <span></span>
            <span></span>
        </div>
    `;

    messages.appendChild(div);

    scrollToBottom();
}

function removeTyping() {

    const typing =
        document.getElementById("typing");

    if (typing) {
        typing.remove();
    }
}

// ======================================================
// ANALYTICS
// ======================================================

function updateAnalytics(metadata) {

    const totalTokens =
        metadata.total_tokens || 0;

    const promptTokens =
        metadata.prompt_tokens || 0;

    const completionTokens =
        metadata.completion_tokens || 0;

    const responseTime =
        metadata.response_time || "N/A";

    const model =
        metadata.model_name || "Unknown";

    const estimatedCost =
        (totalTokens * 0.00000015)
        .toFixed(6);

    document.getElementById(
        "totalTokens"
    ).innerText = totalTokens;

    document.getElementById(
        "promptTokens"
    ).innerText = promptTokens;

    document.getElementById(
        "completionTokens"
    ).innerText = completionTokens;

    document.getElementById(
        "responseTime"
    ).innerText =
        responseTime + "s";

    document.getElementById(
        "cost"
    ).innerText =
        "$" + estimatedCost;

    document.getElementById(
        "model"
    ).innerText =
        model;
}

// ======================================================
// CHAT HISTORY
// ======================================================

function saveChatMessage(text, role) {

    currentChat.messages.push({
        role,
        text
    });

    if (
        currentChat.title === "New Chat" &&
        role === "user"
    ) {

        currentChat.title =
            text.substring(0, 25);

        addChatToSidebar(
            currentChat.title
        );
    }
}

// Upload PDF Logic

async function uploadDocuments(){

    const fileInput =
        document.getElementById(
            "pdfUpload"
        );

    const files =
        fileInput.files;

    if(files.length === 0){

        alert(
            "Select a PDF first."
        );

        return;
    }

    const formData =
        new FormData();

    formData.append(
        "file",
        files[0]
    );

    try{

        const response =
        await fetch(
            "/upload",
            {
                method:"POST",
                body:formData
            }
        );

        const data =
        await response.json();

        alert(
            `Uploaded successfully.
Chunks created: ${data.chunks}`
        );

    }
    catch(error){

        console.error(error);

        alert(
            "Upload failed"
        );
    }
}

function addChatToSidebar(title) {

    const history =
        document.getElementById(
            "chat-history"
        );

    const item =
        document.createElement("div");

    item.className =
        "history-item";

    item.innerText =
        title;

    history.prepend(item);
}

// ======================================================
// WELCOME
// ======================================================

function hideWelcome() {

    const welcome =
        document.querySelector(".welcome");

    if (welcome) {
        welcome.remove();
    }
}

// ======================================================
// SUGGESTION BUTTONS
// ======================================================

function fillPrompt(text) {

    document
        .getElementById("message")
        .value = text;
}

// ======================================================
// NEW CHAT
// ======================================================

function startNewChat() {

    location.reload();
}

// ======================================================
// SIDEBAR TOGGLE
// ======================================================

function initializeSidebarToggles() {

    const leftBtn =
        document.getElementById(
            "toggleLeft"
        );

    const rightBtn =
        document.getElementById(
            "toggleRight"
        );

    if (leftBtn) {

        leftBtn.addEventListener(
            "click",
            () => {

                const sidebar =
                    document.getElementById(
                        "sidebar"
                    );

                sidebar.classList.toggle(
                    "collapsed"
                );

                const icon =
                    leftBtn.querySelector("i");

                if (
                    sidebar.classList.contains(
                        "collapsed"
                    )
                ) {

                    icon.className =
                        "fas fa-bars";

                } else {

                    icon.className =
                        "fas fa-chevron-left";
                }
            }
        );
    }

    if (rightBtn) {

        rightBtn.addEventListener(
            "click",
            () => {

                const analytics =
                    document.getElementById(
                        "analytics"
                    );

                analytics.classList.toggle(
                    "collapsed"
                );

                const icon =
                    rightBtn.querySelector("i");

                if (
                    analytics.classList.contains(
                        "collapsed"
                    )
                ) {

                    icon.className =
                        "fas fa-chart-line";

                } else {

                    icon.className =
                        "fas fa-chevron-right";
                }
            }
        );
    }
}

// ======================================================
// INIT
// ======================================================

document.addEventListener(
    "DOMContentLoaded",
    () => {

        const input =
            document.getElementById(
                "message"
            );

        input.focus();

        input.addEventListener(
            "keydown",
            function (e) {

                if (e.key === "Enter") {
                    sendMessage();
                }
            }
        );

        const newChatBtn =
            document.querySelector(
                ".new-chat-btn"
            );

        if (newChatBtn) {

            newChatBtn.addEventListener(
                "click",
                startNewChat
            );
        }

        initializeSidebarToggles();

        if (
            window.innerWidth < 768
        ) {

            document
                .getElementById(
                    "sidebar"
                )
                .classList.add(
                    "collapsed"
                );

            document
                .getElementById(
                    "analytics"
                )
                .classList.add(
                    "collapsed"
                );
        }
    }
);