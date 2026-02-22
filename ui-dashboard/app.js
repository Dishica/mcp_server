function detectService(query) {
  const lowerQuery = query.toLowerCase();
  
  // Detect Pinterest queries (image-related keywords)
  if (lowerQuery.includes("image") || lowerQuery.includes("picture") || 
      lowerQuery.includes("photo") || lowerQuery.includes("pinterest")) {
    return "pinterest";
  }
  
  // Detect Wayback queries (URL/website/archive related)
  if (lowerQuery.includes("http://") || lowerQuery.includes("https://") || 
      lowerQuery.includes("www.") || lowerQuery.includes(".com") || 
      lowerQuery.includes(".org") || lowerQuery.includes("wayback") ||
      lowerQuery.includes("archive") || lowerQuery.includes("snapshot") ||
      /\b[a-z0-9-]+\.[a-z]{2,}\b/.test(lowerQuery)) {
    return "wayback";
  }
  
  // Default to Omnisearch for all queries
  return "omnisearch";
}

async function runQuery() {
  const query = document.getElementById("query").value;
  const resultBox = document.getElementById("result");

  if (!query.trim()) {
    resultBox.textContent = "Please enter a query.";
    return;
  }

  // Automatically detect which service to use
  const service = detectService(query);
  
  // Clear previous results and show loading with detected service
  resultBox.textContent = `Loading... (using ${service})`;

  try {
    const response = await fetch(`http://127.0.0.1:8000/query?service=${service}&q=${encodeURIComponent(query)}`);
    console.log("Response status:", response.status);
    
    if (!response.ok) {
      throw new Error(`Server error: ${response.status}`);
    }

    const contentType = response.headers.get("content-type") || "";
    console.log("Content type:", contentType);
    
    if (contentType.startsWith("image/")) {
      const blob = await response.blob();
      const objectUrl = URL.createObjectURL(blob);
      resultBox.innerHTML = `<img class="result-image" src="${objectUrl}" alt="Result image">`;
      return;
    }

    const rawText = await response.text();
    console.log("Raw response:", rawText.substring(0, 200));
    const trimmed = rawText.trim();

    const unquoted = (trimmed.startsWith('"') && trimmed.endsWith('"'))
      ? trimmed.slice(1, -1).replace(/\\n/g, "\n").replace(/\\"/g, '"')
      : trimmed;

    const renderImage = (src) => {
      resultBox.innerHTML = `<img class="result-image" src="${src}" alt="Result image">`;
    };
    
    const renderMultipleImages = (images) => {
      console.log("Rendering images:", images);
      const imageGrid = images.map((src, index) => 
        `<img class="grid-image" src="${src}" alt="Result image ${index + 1}" onerror="console.error('Failed to load image:', this.src); this.style.display='none';" crossorigin="anonymous">`
      ).join('');
      resultBox.innerHTML = `<div class="image-grid">${imageGrid}</div>`;
    };

    const isImageUrl = /\.(png|jpg|jpeg)(\?.*)?$/i.test(unquoted);
    const isDataImage = /^data:image\/(png|jpg|jpeg);base64,/i.test(unquoted);
    const isBareBase64 = /^[A-Za-z0-9+/_=\r\n-]+$/.test(unquoted) && unquoted.length > 3000;

    if (isImageUrl || isDataImage) {
      renderImage(unquoted);
      return;
    }
    if (isBareBase64) {
      const dataUrl = `data:image/jpeg;base64,${unquoted.replace(/\r?\n/g, "")}`;
      renderImage(dataUrl);
      return;
    }

    if (service === "wayback" && unquoted.startsWith("https://web.archive.org/")) {
      resultBox.innerHTML = `<a class="wayback-link" href="${unquoted}" target="_blank" rel="noopener">${unquoted}</a>`;
      return;
    }

    try {
      const data = JSON.parse(trimmed);
      console.log("Parsed JSON data:", data);
      
      // Handle multiple images from Pinterest
      if (data && data.images && Array.isArray(data.images)) {
        console.log("Found images array, rendering:", data.images);
        renderMultipleImages(data.images);
        return;
      }
      
      if (typeof data === "string") {
        const dataTrimmed = data.trim();
        if (/^data:image\//i.test(dataTrimmed)) {
          renderImage(dataTrimmed);
          return;
        }
      }
      if (data && typeof data === "object") {
        const candidate = data.image || data.result || data.data;
        if (typeof candidate === "string") {
          const candidateTrimmed = candidate.trim();
          if (/^data:image\//i.test(candidateTrimmed)) {
            renderImage(candidateTrimmed);
            return;
          }
          if (/\.(png|jpg|jpeg)(\?.*)?$/i.test(candidateTrimmed)) {
            renderImage(candidateTrimmed);
            return;
          }
          if (/^[A-Za-z0-9+/_=\r\n-]+$/.test(candidateTrimmed) && candidateTrimmed.length > 3000) {
            const dataUrl = `data:image/jpeg;base64,${candidateTrimmed.replace(/\r?\n/g, "")}`;
            renderImage(dataUrl);
            return;
          }
        }
      }
      resultBox.textContent = JSON.stringify(data, null, 2);
    } catch {
      resultBox.textContent = unquoted;
    }
  } catch (error) {
    resultBox.textContent = `Error: ${error.message}`;
  }
}

// Optional: allow pressing Enter to trigger query
document.getElementById("query").addEventListener("keypress", function(event) {
  if (event.key === "Enter") {
    runQuery();
  }
});

// Voice input functionality
function startVoiceInput() {
  const micButton = document.getElementById("micButton");
  const queryInput = document.getElementById("query");
  
  // Check if browser supports speech recognition
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  
  if (!SpeechRecognition) {
    alert("Sorry, your browser doesn't support voice input. Please use Chrome, Edge, or Safari.");
    return;
  }
  
  const recognition = new SpeechRecognition();
  recognition.lang = 'en-US';
  recognition.interimResults = false;
  recognition.maxAlternatives = 1;
  
  // Start listening
  micButton.classList.add("listening");
  micButton.textContent = "🔴";
  
  recognition.start();
  
  recognition.onresult = function(event) {
    const transcript = event.results[0][0].transcript;
    queryInput.value = transcript;
    micButton.classList.remove("listening");
    micButton.textContent = "🎤";
  };
  
  recognition.onerror = function(event) {
    console.error("Speech recognition error:", event.error);
    micButton.classList.remove("listening");
    micButton.textContent = "🎤";
    if (event.error === 'no-speech') {
      alert("No speech detected. Please try again.");
    } else if (event.error === 'not-allowed') {
      alert("Microphone access denied. Please allow microphone access in your browser settings.");
    } else {
      alert("Voice input error: " + event.error);
    }
  };
  
  recognition.onend = function() {
    micButton.classList.remove("listening");
    micButton.textContent = "🎤";
  };
}