import React, { useEffect, useRef, useState } from "react";
import { useDispatch, useSelector } from "react-redux";
import { Sparkles, UploadCloud, FileText, Send, Bot } from "lucide-react";
import {
  setRawText,
  setExtractionProgress,
  addChatMessage,
  analyzeComplaint,
} from "../features/aiAssistant/aiAssistantSlice";

const READABLE_TEXT_EXTENSIONS = [".txt", ".eml"];

export default function AiAssistantPanel() {
  const dispatch = useDispatch();
  const { rawText, isAnalyzing, extractionProgress, chatMessages } = useSelector(
    (state) => state.aiAssistant
  );
  const [showPasteBox, setShowPasteBox] = useState(false);
  const [chatInput, setChatInput] = useState("");
  const [isDragging, setIsDragging] = useState(false);
  const progressIntervalRef = useRef(null);
  const chatEndRef = useRef(null);

  // Simulate a progress bar filling up while the real request is in
  // flight — the backend doesn't stream progress, so this just gives
  // visual feedback that something is happening rather than a frozen UI.
  const progressValueRef = useRef(0);

  useEffect(() => {
    if (isAnalyzing) {
      progressValueRef.current = 10;
      progressIntervalRef.current = setInterval(() => {
        if (progressValueRef.current < 90) {
          progressValueRef.current += 10;
          dispatch(setExtractionProgress(progressValueRef.current));
        }
      }, 400);
    } else if (progressIntervalRef.current) {
      clearInterval(progressIntervalRef.current);
    }
    return () => clearInterval(progressIntervalRef.current);
  }, [isAnalyzing, dispatch]);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [chatMessages]);

  const runAnalysis = (text) => {
    if (!text || text.trim().length < 5) {
      dispatch(
        addChatMessage({
          role: "assistant",
          text: "That looks too short to analyze — paste the full complaint text.",
        })
      );
      return;
    }
    dispatch(analyzeComplaint({ rawText: text }));
  };

  const handleFile = (file) => {
    const isReadable = READABLE_TEXT_EXTENSIONS.some((ext) =>
      file.name.toLowerCase().endsWith(ext)
    );

    if (!isReadable) {
      dispatch(
        addChatMessage({
          role: "assistant",
          text: `"${file.name}" can't be read directly in this demo (PDF/DOCX parsing isn't wired up). Please open it and paste the text instead.`,
        })
      );
      return;
    }

    const reader = new FileReader();
    reader.onload = (e) => {
      const text = e.target.result;
      dispatch(setRawText(text));
      runAnalysis(text);
    };
    reader.readAsText(file);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setIsDragging(false);
    const file = e.dataTransfer.files?.[0];
    if (file) handleFile(file);
  };

  const handleBrowse = (e) => {
    const file = e.target.files?.[0];
    if (file) handleFile(file);
  };

  const handleAnalyzePasted = () => {
    runAnalysis(rawText);
  };

  const handleSendChat = () => {
    if (!chatInput.trim()) return;
    dispatch(addChatMessage({ role: "user", text: chatInput }));

    // If nothing's been analyzed yet, treat the chat message itself as the
    // complaint text to analyze — otherwise just acknowledge it (a full
    // Q&A backend endpoint would be a natural next extension here).
    if (!rawText) {
      dispatch(setRawText(chatInput));
      runAnalysis(chatInput);
    } else {
      dispatch(
        addChatMessage({
          role: "assistant",
          text: "Noted. Free-form Q&A about the complaint isn't wired to the backend yet — for now I can only extract details from pasted/uploaded complaint text.",
        })
      );
    }
    setChatInput("");
  };

  return (
    <div className="card assistant-card">
      <div className="card-header">
        <div className="assistant-title">
          <Sparkles size={18} className="icon-accent" />
          <h1>AI Complaint Intake Assistant</h1>
        </div>
        <span className="badge badge-blue">BETA</span>
      </div>

      <div
        className={`dropzone ${isDragging ? "dropzone-active" : ""}`}
        onDragOver={(e) => {
          e.preventDefault();
          setIsDragging(true);
        }}
        onDragLeave={() => setIsDragging(false)}
        onDrop={handleDrop}
      >
        <UploadCloud size={22} className="icon-muted" />
        <p>
          Drag &amp; drop complaint document here
          <br />
          or{" "}
          <label className="link-button">
            click to browse
            <input type="file" hidden onChange={handleBrowse} />
          </label>
        </p>
      </div>

      <div className="or-divider">OR</div>

      <button
        type="button"
        className="paste-toggle"
        onClick={() => setShowPasteBox((v) => !v)}
      >
        <FileText size={16} /> Paste Complaint Text / Email
      </button>

      {showPasteBox && (
        <div className="paste-box">
          <textarea
            rows={5}
            placeholder="Paste the complaint email or text here..."
            value={rawText}
            onChange={(e) => dispatch(setRawText(e.target.value))}
          />
          <button
            type="button"
            className="btn btn-primary btn-small"
            onClick={handleAnalyzePasted}
            disabled={isAnalyzing}
          >
            {isAnalyzing ? "Analyzing..." : "Analyze with AI"}
          </button>
        </div>
      )}

      <div className="info-box">
        Supported formats: PDF, DOCX, TXT, EML
        <br />
        Max file size: 10MB
      </div>

      {(isAnalyzing || extractionProgress > 0) && (
        <div className="progress-section">
          <div className="progress-header">
            <span>EXTRACTION PROGRESS</span>
            <span>{extractionProgress}%</span>
          </div>
          <div className="progress-track">
            <div className="progress-fill" style={{ width: `${extractionProgress}%` }} />
          </div>
          {isAnalyzing && (
            <p className="progress-note">
              Analyzing document content and extracting key details. Please wait, this may
              take a few moments.
            </p>
          )}
        </div>
      )}

      <div className="chat-section">
        <span className="chat-label">AI ASSISTANT</span>
        <div className="chat-messages">
          {chatMessages.map((msg, i) => (
            <div key={i} className={`chat-bubble chat-bubble-${msg.role}`}>
              {msg.role === "assistant" && <Bot size={14} className="chat-icon" />}
              <span>{msg.text}</span>
            </div>
          ))}
          <div ref={chatEndRef} />
        </div>
      </div>

      <div className="chat-input-row">
        <input
          type="text"
          placeholder="Ask me anything about this complaint..."
          value={chatInput}
          onChange={(e) => setChatInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleSendChat()}
        />
        <button type="button" className="btn-icon" onClick={handleSendChat}>
          <Send size={16} />
        </button>
      </div>
      <p className="disclaimer">AI responses may contain errors. Please verify information.</p>
    </div>
  );
}