import React, { useState } from "react";
import { useDispatch, useSelector } from "react-redux";
import { RotateCcw, Save } from "lucide-react";
import { setField, resetForm, markSaved } from "../features/complaintForm/complaintFormSlice";
import { addChatMessage } from "../features/aiAssistant/aiAssistantSlice";
import { resolveProductId, resolveBatchId, createComplaint } from "../services/api";
import {
  COMPLAINT_SOURCE_OPTIONS,
  COMPLAINT_TYPE_OPTIONS,
  SEVERITY_OPTIONS,
  PRIORITY_OPTIONS,
} from "../utils/enumOptions";

// Small reusable field components keep the JSX below readable.
const TextField = ({ label, field, value, onChange, placeholder, type = "text" }) => (
  <div className="field">
    <label>{label}</label>
    <input
      type={type}
      value={value}
      placeholder={placeholder || "Awaiting AI extraction..."}
      onChange={(e) => onChange(field, e.target.value)}
    />
  </div>
);

const SelectField = ({ label, field, value, onChange, options }) => (
  <div className="field">
    <label>{label}</label>
    <select value={value} onChange={(e) => onChange(field, e.target.value)}>
      <option value="">Awaiting AI extraction...</option>
      {options.map((opt) => (
        <option key={opt.value} value={opt.value}>
          {opt.label}
        </option>
      ))}
    </select>
  </div>
);

export default function LogComplaintForm() {
  const dispatch = useDispatch();
  const form = useSelector((state) => state.complaintForm);
  const [isSaving, setIsSaving] = useState(false);

  const handleChange = (field, value) => {
    dispatch(setField({ field, value }));
  };

  const handleReset = () => {
    dispatch(resetForm());
  };

  const handleSave = async () => {
    if (!form.customerName || !form.description) {
      dispatch(
        addChatMessage({
          role: "assistant",
          text: "Please fill in at least the customer name and complaint description before saving.",
        })
      );
      return;
    }

    setIsSaving(true);
    try {
      // The AI only gives us product/batch NAMES as free text — resolve
      // (or create) the actual database records before submitting.
      const productId = await resolveProductId(form.productName, {
        strength: form.productStrength,
      });
      const batchId = form.batchNumber
        ? await resolveBatchId(productId, form.batchNumber, {
            manufacturingDate: form.manufacturingDate || null,
            expiryDate: form.expiryDate || null,
          })
        : null;

      const complaint = await createComplaint({
        customer_name: form.customerName,
        customer_email: null,
        customer_phone: null,
        channel: form.complaintSource || "portal",
        product_id: productId,
        batch_id: batchId,
        description: form.description,
        complaint_date: form.complaintDate || null,
        quantity_affected: form.quantityAffected ? Number(form.quantityAffected) : null,
        quantity_unit: form.quantityUnit || "units",
        category: form.complaintType || null,
        severity: form.initialSeverity || null,
        priority: form.priority || null,
      });

      dispatch(markSaved());
      dispatch(
        addChatMessage({
          role: "assistant",
          text: `Saved as ${complaint.complaint_number}.`,
        })
      );
    } catch (err) {
      // Our fetch wrapper (services/api.js) already sets a readable
      // .message on the thrown Error.
      dispatch(addChatMessage({ role: "assistant", text: `Couldn't save: ${err.message}` }));
    } finally {
      setIsSaving(false);
    }
  };

  return (
    <div className="card form-card">
      <div className="card-header">
        <div>
          <h1>Log Customer Complaint</h1>
          <p className="subtitle">API &amp; FDF Quality Assurance Module</p>
        </div>
        <span className="badge badge-amber">{form.statusLabel}</span>
      </div>

      <section>
        <h2 className="section-title">1. ORIGIN &amp; CUSTOMER DETAILS</h2>
        <div className="field-grid">
          <SelectField
            label="Complaint Source"
            field="complaintSource"
            value={form.complaintSource}
            onChange={handleChange}
            options={COMPLAINT_SOURCE_OPTIONS}
          />
          <TextField
            label="Customer Name"
            field="customerName"
            value={form.customerName}
            onChange={handleChange}
          />
        </div>
      </section>

      <section>
        <h2 className="section-title">2. PRODUCT &amp; BATCH IDENTIFICATION</h2>
        <div className="field-grid">
          <TextField
            label="Product Name"
            field="productName"
            value={form.productName}
            onChange={handleChange}
          />
          <TextField
            label="Product Strength/Grade"
            field="productStrength"
            value={form.productStrength}
            onChange={handleChange}
          />
          <TextField
            label="Batch/Lot Number"
            field="batchNumber"
            value={form.batchNumber}
            onChange={handleChange}
          />
          <TextField
            label="Manufacturing Date"
            field="manufacturingDate"
            value={form.manufacturingDate}
            onChange={handleChange}
            type="date"
          />
          <TextField
            label="Expiry Date"
            field="expiryDate"
            value={form.expiryDate}
            onChange={handleChange}
            type="date"
          />
          <div className="field">
            <label>Quantity Affected</label>
            <div className="input-with-unit">
              <input
                type="number"
                value={form.quantityAffected}
                placeholder="Awaiting AI extraction..."
                onChange={(e) => handleChange("quantityAffected", e.target.value)}
              />
              <select
                value={form.quantityUnit}
                onChange={(e) => handleChange("quantityUnit", e.target.value)}
              >
                <option value="units">units</option>
                <option value="kg">kg</option>
                <option value="tablets">tablets</option>
                <option value="vials">vials</option>
              </select>
            </div>
          </div>
        </div>
      </section>

      <section>
        <h2 className="section-title">3. COMPLAINT DETAILS</h2>
        <div className="field-grid">
          <SelectField
            label="Complaint Type"
            field="complaintType"
            value={form.complaintType}
            onChange={handleChange}
            options={COMPLAINT_TYPE_OPTIONS}
          />
          <TextField
            label="Complaint Date"
            field="complaintDate"
            value={form.complaintDate}
            onChange={handleChange}
            type="date"
          />
        </div>
        <div className="field full-width">
          <label>Detailed Complaint Description</label>
          <textarea
            rows={4}
            value={form.description}
            placeholder="Awaiting AI extraction..."
            onChange={(e) => handleChange("description", e.target.value)}
          />
        </div>
      </section>

      <section>
        <h2 className="section-title">4. INITIAL ASSESSMENT &amp; PRIORITY</h2>
        <div className="field-grid">
          <SelectField
            label="Initial Severity"
            field="initialSeverity"
            value={form.initialSeverity}
            onChange={handleChange}
            options={SEVERITY_OPTIONS}
          />
          <SelectField
            label="Priority"
            field="priority"
            value={form.priority}
            onChange={handleChange}
            options={PRIORITY_OPTIONS}
          />
        </div>
      </section>

      <div className="form-actions">
        <button className="btn btn-ghost" onClick={handleReset} type="button">
          <RotateCcw size={16} /> Reset Form
        </button>
        <button className="btn btn-primary" onClick={handleSave} disabled={isSaving} type="button">
          <Save size={16} /> {isSaving ? "Saving..." : "Save Complaint"}
        </button>
      </div>
    </div>
  );
}