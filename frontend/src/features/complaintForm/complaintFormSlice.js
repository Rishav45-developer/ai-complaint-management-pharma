import { createSlice } from "@reduxjs/toolkit";
import {
  normalizeToOption,
  COMPLAINT_SOURCE_OPTIONS,
  COMPLAINT_TYPE_OPTIONS,
  SEVERITY_OPTIONS,
  PRIORITY_OPTIONS,
} from "../../utils/enumOptions";

const initialState = {
  // Section 1: Origin & Customer Details
  complaintSource: "",
  customerName: "",

  // Section 2: Product & Batch Identification
  productName: "",
  productStrength: "",
  batchNumber: "",
  manufacturingDate: "",
  expiryDate: "",
  quantityAffected: "",
  quantityUnit: "units",

  // Section 3: Complaint Details
  complaintType: "",
  complaintDate: "",
  description: "",

  // Section 4: Initial Assessment & Priority
  initialSeverity: "",
  priority: "",

  // Meta
  statusLabel: "Pending Triage", // shown as the badge top-right of the form
};

const complaintFormSlice = createSlice({
  name: "complaintForm",
  initialState,
  reducers: {
    setField: (state, action) => {
      const { field, value } = action.payload;
      state[field] = value;
    },
    // Called once the AI Copilot returns its extraction — bulk-fills every
    // field it managed to find, and leaves anything it didn't find alone
    // (empty fields stay empty and the user fills them by hand).
    setFieldsFromAI: (state, action) => {
      const ai = action.payload;

      if (ai.extracted_complaint_source)
        state.complaintSource = normalizeToOption(ai.extracted_complaint_source, COMPLAINT_SOURCE_OPTIONS);
      if (ai.extracted_customer_name) state.customerName = ai.extracted_customer_name;

      if (ai.extracted_product_name) state.productName = ai.extracted_product_name;
      if (ai.extracted_product_strength) state.productStrength = ai.extracted_product_strength;
      if (ai.extracted_batch_number) state.batchNumber = ai.extracted_batch_number;
      if (ai.extracted_manufacturing_date) state.manufacturingDate = ai.extracted_manufacturing_date;
      if (ai.extracted_expiry_date) state.expiryDate = ai.extracted_expiry_date;
      if (ai.extracted_quantity_affected != null) state.quantityAffected = ai.extracted_quantity_affected;
      if (ai.extracted_quantity_unit) state.quantityUnit = ai.extracted_quantity_unit;

      if (ai.suggested_category)
        state.complaintType = normalizeToOption(ai.suggested_category, COMPLAINT_TYPE_OPTIONS);
      if (ai.extracted_complaint_date) state.complaintDate = ai.extracted_complaint_date;
      if (ai.summary) state.description = ai.summary;

      if (ai.suggested_severity)
        state.initialSeverity = normalizeToOption(ai.suggested_severity, SEVERITY_OPTIONS);
      if (ai.suggested_priority)
        state.priority = normalizeToOption(ai.suggested_priority, PRIORITY_OPTIONS);

      state.statusLabel = "Triaged";
    },
    markSaved: (state) => {
      state.statusLabel = "Logged";
    },
    resetForm: () => initialState,
  },
});

export const { setField, setFieldsFromAI, markSaved, resetForm } = complaintFormSlice.actions;
export default complaintFormSlice.reducer;