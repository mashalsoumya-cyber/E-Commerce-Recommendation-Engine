const userSelect = document.querySelector("#userSelect");
const productSelect = document.querySelector("#productSelect");
const categorySelect = document.querySelector("#categorySelect");
const results = document.querySelector("#results");
const resultTitle = document.querySelector("#resultTitle");
const resultSubtitle = document.querySelector("#resultSubtitle");

async function getJson(url) {
  const response = await fetch(url);
  if (!response.ok) throw new Error(`Request failed: ${response.status}`);
  return response.json();
}

function money(value) {
  return new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" }).format(value);
}

function renderCards(items, mode = "recommend") {
  results.innerHTML = "";
  items.forEach((item) => {
    const product = item.product || item;
    const score = item.score ?? item.similarity ?? product.rating;
    const reasons = item.reasons ? item.reasons.join(", ") : `${product.rating} rating, ${product.popularity} popularity`;
    const imageUrl = `images/${product.product_id}.svg`;
    const card = document.createElement("article");
    card.className = "product-card";
    card.innerHTML = `
      <img class="product-image" src="${imageUrl}" alt="${product.title}" loading="lazy">
      <div>
        <h3>${product.title}</h3>
        <p class="score">${mode === "similar" ? "Similarity" : "Score"}: ${Number(score).toFixed(3)}</p>
      </div>
      <div class="meta">
        <span class="pill">${product.product_id}</span>
        <span class="pill">${product.category}</span>
        <span class="pill">${product.brand}</span>
        <span class="pill">${money(product.price)}</span>
      </div>
      <p class="reasons">${reasons}</p>
    `;
    results.appendChild(card);
  });
}

async function loadMeta() {
  const meta = await getJson("/api/meta");
  document.querySelector("#productCount").textContent = meta.products.length;
  document.querySelector("#userCount").textContent = meta.users.length;

  userSelect.innerHTML = meta.users
    .map((user) => `<option value="${user.user_id}">${user.user_id} - ${user.name}</option>`)
    .join("");
  productSelect.innerHTML = meta.products
    .map((product) => `<option value="${product.product_id}">${product.product_id} - ${product.title}</option>`)
    .join("");
  categorySelect.innerHTML = meta.categories
    .map((category) => `<option value="${category}">${category}</option>`)
    .join("");
}

async function showRecommendations() {
  const userId = userSelect.value;
  const items = await getJson(`/api/recommend?user_id=${encodeURIComponent(userId)}&top=8`);
  resultTitle.textContent = `Personalized Recommendations for ${userId}`;
  resultSubtitle.textContent = "Already purchased products are filtered out, then results are diversified.";
  renderCards(items);
}

async function showSimilar() {
  const productId = productSelect.value;
  const items = await getJson(`/api/similar?product_id=${encodeURIComponent(productId)}`);
  resultTitle.textContent = `Similar Products to ${productId}`;
  resultSubtitle.textContent = "Similarity uses shared tags, category, brand, and price closeness.";
  renderCards(items, "similar");
}

async function showCategoryTop() {
  const category = categorySelect.value;
  const items = await getJson(`/api/category?category=${encodeURIComponent(category)}`);
  resultTitle.textContent = `Top ${category} Products`;
  resultSubtitle.textContent = "Category ranking is sorted by product popularity.";
  renderCards(items, "category");
}

document.querySelector("#recommendBtn").addEventListener("click", showRecommendations);
document.querySelector("#similarBtn").addEventListener("click", showSimilar);
document.querySelector("#categoryBtn").addEventListener("click", showCategoryTop);

loadMeta().then(showRecommendations).catch((error) => {
  results.innerHTML = `<p>${error.message}</p>`;
});
