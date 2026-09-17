import { createSlice, createAsyncThunk } from "@reduxjs/toolkit";
import { analyzeComplaintText } from "../../services/api";
import { setFieldsFromAI } from "../complaintForm/complaintFormSlice";

const initialState = {
  rawText: "",
  isAnalyzing: false,
  extractionProgress: 0,
  lastResult: null,        // full AiCopilotAnalyzeResponse, kept for the chat + duplicate/completeness display
  error: null,
  chatMessages: [
    {
      role: "assistant",
      text: "Upload a complaint document or paste text above. I will automatically extract the details and populate the form for you.",
    },
  ],
};

/**
 * Runs the analysis and, on success, immediately dispatches the result
 * into the complaint form slice so the left-hand form fills in. This is
 * the one thunk that bridges the two slices.
 */
export const analyzeComplaint = createAsyncThunk(
  "aiAssistant/analyzeComplaint",
  async ({ rawText, productId, batchId }, { dispatch, rejectWithValue }) => {
    try {
      const result = await analyzeComplaintText({ rawText, productId, batchId });
      dispatch(setFieldsFromAI(result));
      return result;
    } catch (err) {
      // Our fetch wrapper (services/api.js) already turns a bad response
      // into an Error with a readable .message.
      return rejectWithValue(err.message || "Something went wrong analyzing the complaint.");
    }
  }
);

const aiAssistantSlice = createSlice({
  name: "aiAssistant",
  initialState,
  reducers: {
    setRawText: (state, action) => {
      state.rawText = action.payload;
    },
    setExtractionProgress: (state, action) => {
      state.extractionProgress = action.payload;
    },
    addChatMessage: (state, action) => {
      state.chatMessages.push(action.payload);
    },
    resetAssistant: () => initialState,
  },
  extraReducers: (builder) => {
    builder
      .addCase(analyzeComplaint.pending, (state) => {
        state.isAnalyzing = true;
        state.extractionProgress = 10;
        state.error = null;
      })
      .addCase(analyzeComplaint.fulfilled, (state, action) => {
        state.isAnalyzing = false;
        state.extractionProgress = 100;
        state.lastResult = action.payload;

        const flags = [];
        if (action.payload.is_adverse_event_flagged) {
          flags.push("⚠️ This looks like a potential adverse event — flagged for pharmacovigilance review.");
        }
        if (action.payload.missing_information?.length) {
          flags.push(`Missing info: ${action.payload.missing_information.join(", ")}.`);
        }
        if (action.payload.duplicate_matches?.length) {
          flags.push(
            `Possible duplicate of ${action.payload.duplicate_matches
              .map((m) => m.complaint_number)
              .join(", ")}.`
          );
        }

        state.chatMessages.push({
          role: "assistant",
          text:
            `Extracted the complaint details and filled in the form. ${action.payload.reasoning || ""}` +
            (flags.length ? "\n\n" + flags.join(" ") : ""),
        });
      })
      .addCase(analyzeComplaint.rejected, (state, action) => {
        state.isAnalyzing = false;
        state.extractionProgress = 0;
        state.error = action.payload;
        state.chatMessages.push({
          role: "assistant",
          text: `I couldn't analyze that: ${action.payload}`,
        });
      });
  },
});

export const { setRawText, setExtractionProgress, addChatMessage, resetAssistant } =
  aiAssistantSlice.actions;
export default aiAssistantSlice.reducer;