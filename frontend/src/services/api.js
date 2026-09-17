// Points at your FastAPI backend. Override with REACT_APP_API_BASE_URL in
// a .env file if your backend runs somewhere other than localhost:8000.
const API_BASE_URL = process.env.REACT_APP_API_BASE_URL || "http://localhost:8000";

/**
 * Small wrapper around fetch so every call doesn't repeat the same
 * boilerplate: setting headers, parsing JSON, and turning a non-2xx
 * response into a thrown Error with a readable message (FastAPI's
 * validation errors come back as { detail: [...] } or { detail: "..." }).
 */
async function request(path, options = {}) {
  const res = await fetch(`${API_BASE_URL}${path}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {}),
    },
  });

  let data = null;
  try {
    data = await res.json();
  } catch {
    // Response had no JSON body (e.g. a plain 500 HTML page) — that's fine,
    // we just won't have `data` to read a message from below.
  }

  if (!res.ok) {
    let message = `Request failed with status ${res.status}`;
    if (data?.detail) {
      message = Array.isArray(data.detail)
        ? data.detail.map((d) => d.msg || JSON.stringify(d)).join(", ")
        : data.detail;
    }
    const error = new Error(message);
    error.status = res.status;
    error.data = data;
    throw error;
  }

  return data;
}

// ---------- Products & batches ----------

export const getProducts = () => request("/products");

export const createProduct = (payload) =>
  request("/products", {
    method: "POST",
    body: JSON.stringify(payload),
  });

export const getBatches = (productId) => request(`/products/${productId}/batches`);

export const createBatch = (productId, payload) =>
  request(`/products/${productId}/batches`, {
    method: "POST",
    body: JSON.stringify(payload),
  });

/**
 * The AI only extracts a product NAME and batch NUMBER as free text — it
 * doesn't know our database IDs. Before we can save a Complaint (which
 * needs real product_id/batch_id foreign keys), we look for an existing
 * product/batch with a matching name, and create one on the fly if none
 * exists. This keeps the intake flow smooth: the user doesn't have to
 * pre-register every product before logging a complaint about it.
 */
export const resolveProductId = async (productName, extra = {}) => {
  if (!productName) return null;

  const products = await getProducts();
  const match = products.find(
    (p) => p.name.trim().toLowerCase() === productName.trim().toLowerCase()
  );
  if (match) return match.id;

  const created = await createProduct({
    name: productName,
    product_code: `AUTO-${Date.now()}`,
    product_type: "fdf",
    dosage_form: null,
    strength: extra.strength || null,
  });
  return created.id;
};

export const resolveBatchId = async (productId, batchNumber, extra = {}) => {
  if (!productId || !batchNumber) return null;

  const batches = await getBatches(productId);
  const match = batches.find(
    (b) => b.batch_number.trim().toLowerCase() === batchNumber.trim().toLowerCase()
  );
  if (match) return match.id;

  const created = await createBatch(productId, {
    batch_number: batchNumber,
    product_id: productId,
    manufacture_date: extra.manufacturingDate || null,
    expiry_date: extra.expiryDate || null,
  });
  return created.id;
};

// ---------- AI Copilot ----------

export const analyzeComplaintText = ({ rawText, productId, batchId }) =>
  request("/ai-copilot/analyze", {
    method: "POST",
    body: JSON.stringify({
      raw_text: rawText,
      product_id: productId || null,
      batch_id: batchId || null,
    }),
  });

// ---------- Complaints ----------

export const createComplaint = (payload) =>
  request("/complaints", {
    method: "POST",
    body: JSON.stringify(payload),
  });

export const listComplaints = () => request("/complaints");