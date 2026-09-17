// These lists mirror the enums defined in the backend
// (app/models/enums.py). Keep them in sync if the backend changes.

export const COMPLAINT_SOURCE_OPTIONS = [
  { value: "email", label: "Email" },
  { value: "phone", label: "Phone" },
  { value: "portal", label: "Portal" },
  { value: "letter", label: "Letter" },
  { value: "sales_rep", label: "Sales Rep" },
];

export const COMPLAINT_TYPE_OPTIONS = [
  { value: "product_quality", label: "Product Quality" },
  { value: "packaging", label: "Packaging" },
  { value: "labeling", label: "Labeling" },
  { value: "efficacy", label: "Efficacy" },
  { value: "adverse_event", label: "Adverse Event" },
  { value: "documentation", label: "Documentation" },
  { value: "delivery", label: "Delivery" },
  { value: "counterfeit_suspected", label: "Counterfeit Suspected" },
  { value: "other", label: "Other" },
];

export const SEVERITY_OPTIONS = [
  { value: "critical", label: "Critical" },
  { value: "major", label: "Major" },
  { value: "minor", label: "Minor" },
];

export const PRIORITY_OPTIONS = [
  { value: "urgent", label: "Urgent" },
  { value: "high", label: "High" },
  { value: "medium", label: "Medium" },
  { value: "low", label: "Low" },
];

/**
 * The AI returns free-text guesses (e.g. "Email", "phone call") for some
 * fields. This matches that guess against the closest valid option value
 * so a <select> can actually show it selected, instead of showing nothing.
 */
export const normalizeToOption = (rawValue, options) => {
  if (!rawValue) return "";
  const normalized = rawValue.trim().toLowerCase();

  const exact = options.find((o) => o.value === normalized);
  if (exact) return exact.value;

  const partial = options.find(
    (o) =>
      normalized.includes(o.value.replace("_", " ")) ||
      normalized.includes(o.label.toLowerCase())
  );
  return partial ? partial.value : "";
};