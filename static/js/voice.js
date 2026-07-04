/**
 * Voice Calculator Module
 * Handles speech recognition and text-to-speech for calculator application
 */

// DOM Elements
const voiceBtn = document.getElementById("voice-btn");
const calculateBtn = document.getElementById("calculate-btn");
const clearBtn = document.getElementById("clear-btn");
const input = document.getElementById("expression");
const resultContainer = document.getElementById("result-container");
const resultElement = document.getElementById("result");
const errorContainer = document.getElementById("error-container");
const errorMessage = document.getElementById("error-message");
const speakResultBtn = document.getElementById("speak-result-btn");
const browserAlert = document.getElementById("browser-alert");

// Speech Recognition API
const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
const SpeechSynthesis = window.speechSynthesis;

// State management
let recognition = null;
let isListening = false;

/**
 * Initialize speech recognition
 */
function initSpeechRecognition() {
    if (!browserAlert) return;
    if (!voiceBtn) return;
    if (!SpeechRecognition) {
        browserAlert.classList.remove("d-none");
        voiceBtn.disabled = true;
        return;
    }

    recognition = new SpeechRecognition();
    recognition.lang = "en-US";
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;
    recognition.continuous = false;

    // Handle successful speech recognition
    recognition.onresult = function (event) {
        if (!input) return;
        const transcript = event.results[0][0].transcript;
        input.value = transcript;
        stopListening();
        hideError();
        
        // Automatically calculate and speak the result (hands-free experience)
        calculateAndSpeak();
    };

    // Handle errors
    recognition.onerror = function (event) {
        handleSpeechError(event.error);
        stopListening();
    };

    // Handle end of speech
    recognition.onend = function () {
        stopListening();
    };
}

/**
 * Start listening for voice input
 */
function startListening() {
    if (!recognition) {
        showError("Speech Recognition is not available.");
        return;
    }

    hideError();
    isListening = true;
    if (voiceBtn) {
        voiceBtn.classList.add("active");
        voiceBtn.textContent = "🎤 Listening...";
    }
    
    try {
        recognition.start();
    } catch (error) {
        // Silently handle "Already started" errors
        if (error.message !== "Already started") {
            showError("Failed to start voice recognition.");
        }
    }
}

/**
 * Stop listening for voice input
 */
function stopListening() {
    isListening = false;
    if (voiceBtn) {
        voiceBtn.classList.remove("active");
        voiceBtn.textContent = "🎤 Voice";
    }
}

/**
 * Handle speech recognition errors
 */
function handleSpeechError(error) {
    const errorMessages = {
        "no-speech": "No speech was detected. Please try again.",
        "network": "Network error. Please check your internet connection.",
        "permission-denied": "Microphone permission was denied.",
        "service-not-allowed": "Speech Recognition service is not allowed.",
        "bad-grammar": "Grammar error in speech recognition.",
        "audio-capture": "No microphone detected.",
    };

    const message = errorMessages[error] || `Speech recognition error: ${error}`;
    showError(message);
}

/**
 * Calculate the expression and automatically speak the result
 * Used for hands-free voice input workflow
 */
function calculateAndSpeak() {
    // Execute the calculation
    calculateExpression();
    
    // If calculation was successful (no errors), speak the result
    // Check if error container is hidden (indicating success)
    if (errorContainer && errorContainer.classList.contains("d-none")) {
        // Small delay to ensure result has been displayed and DOM is updated
        setTimeout(() => {
            speakResult();
        }, 300);
    }
}

/**
 * Calculate the expression
 */
function calculateExpression() {
    if (!input) return;
    const expression = input.value.trim();

    // Validate input
    if (!expression) {
        showError("Please enter an expression or use voice input.");
        return;
    }

    hideError();

    try {
        // Basic sanitization - allow only numbers and operators
        const sanitized = expression.replace(/[^0-9+\-*/.().\s]/g, "");

        if (!sanitized) {
            showError("Invalid expression. Please use only numbers and operators (+, -, *, /).");
            return;
        }

        // Evaluate expression
        // eslint-disable-next-line no-eval
        const result = eval(sanitized);

        // Validate result
        if (typeof result !== "number" || isNaN(result)) {
            showError("Invalid calculation result.");
            return;
        }

        // Display result
        displayResult(result);

    } catch (error) {
        showError(`Calculation error: ${error.message}`);
    }
}

/**
 * Display the calculation result
 */
function displayResult(result) {
    if (!resultElement || !resultContainer) return;
    resultElement.textContent = result;
    resultContainer.classList.remove("d-none");
}

/**
 * Speak the result aloud
 */
function speakResult() {
    if (!SpeechSynthesis) {
        showError("Text-to-speech is not supported in your browser.");
        return;
    }
    if (!resultElement) return;

    const resultText = resultElement.textContent;
    if (!resultText) {
        showError("No result to read.");
        return;
    }

    // Cancel any ongoing speech
    SpeechSynthesis.cancel();

    // Create utterance
    const utterance = new SpeechSynthesisUtterance(
        `The result is ${resultText}`
    );
    utterance.lang = "en-US";
    utterance.rate = 1;
    utterance.pitch = 1;
    utterance.volume = 1;

    // Speak
    SpeechSynthesis.speak(utterance);
}

/**
 * Show error message
 */
function showError(message) {
    if (errorMessage && errorContainer && resultContainer) {
        errorMessage.textContent = message;
        errorContainer.classList.remove("d-none");
        resultContainer.classList.add("d-none");
    }
}

/**
 * Hide error message
 */
function hideError() {
    if (errorContainer) {
        errorContainer.classList.add("d-none");
    }
}

/**
 * Clear input field
 */
function clearInput() {
    if (!input || !resultContainer || !errorContainer) return;
    input.value = "";
    resultContainer.classList.add("d-none");
    errorContainer.classList.add("d-none");
    input.focus();
}

/**
 * Event Listeners
 */

// Voice button - Start/Stop listening
if (voiceBtn) {
    voiceBtn.addEventListener("click", () => {
        if (isListening) {
            stopListening();
        } else {
            startListening();
        }
    });
}

// Calculate button
if (calculateBtn) {
    calculateBtn.addEventListener("click", calculateExpression);
}

// Clear button
if (clearBtn) {
    clearBtn.addEventListener("click", clearInput);
}

// Speak result button
if (speakResultBtn) {
    speakResultBtn.addEventListener("click", speakResult);
}

// Enter key support
if (input) {
    input.addEventListener("keypress", (event) => {
        if (event.key === "Enter") {
            calculateExpression();
        }
    });
}

/**
 * Initialize on page load
 */
document.addEventListener("DOMContentLoaded", () => {
    initSpeechRecognition();
    if (input) {
        input.focus();
    }
});
