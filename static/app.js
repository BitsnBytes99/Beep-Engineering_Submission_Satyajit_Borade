const searchInput = document.getElementById("search-input");
const citySelect = document.getElementById("city-select");
const fresherCheckbox = document.getElementById("fresher-checkbox");
const clearBtn = document.getElementById("clear-btn");
const jobCount = document.getElementById("job-count");
const statusBox = document.getElementById("status-box");
const jobsGrid = document.getElementById("jobs-grid");

const knownCities = new Set();
let activeController = null;
let debounceTimer = null;

function setStatus(message, isError = false) {
  if (!message) {
    statusBox.hidden = true;
    statusBox.textContent = "";
    statusBox.classList.remove("is-error");
    return;
  }
  statusBox.hidden = false;
  statusBox.textContent = message;
  statusBox.setAttribute("role", isError ? "alert" : "status");
  statusBox.classList.toggle("is-error", isError);
}

function updateCityOptions(jobs) {
  let added = false;
  for (const job of jobs) {
    if (job.city && !knownCities.has(job.city)) {
      knownCities.add(job.city);
      added = true;
    }
  }
  if (!added) return;

  const selected = citySelect.value;
  const sortedCities = Array.from(knownCities).sort((a, b) => a.localeCompare(b));

  citySelect.innerHTML = "";
  const defaultOption = document.createElement("option");
  defaultOption.value = "";
  defaultOption.textContent = "All cities";
  citySelect.appendChild(defaultOption);

  for (const city of sortedCities) {
    const option = document.createElement("option");
    option.value = city;
    option.textContent = city;
    citySelect.appendChild(option);
  }
  citySelect.value = selected;
}

function buildJobsUrl() {
  const params = new URLSearchParams();
  const q = searchInput.value.trim();
  const city = citySelect.value;
  const fresherOnly = fresherCheckbox.checked;

  if (city) params.set("city", city);
  if (q) params.set("q", q);
  params.set("fresher_only", String(fresherOnly));

  return `/jobs?${params.toString()}`;
}

function isSafeHttpUrl(rawUrl) {
  try {
    const parsed = new URL(rawUrl, window.location.origin);
    return parsed.protocol === "http:" || parsed.protocol === "https:";
  } catch {
    return false;
  }
}

function createJobCard(job) {
  const card = document.createElement("article");
  card.className = "job-card";

  const header = document.createElement("div");
  header.className = "job-card-header";

  const title = document.createElement("h2");
  title.className = "job-title";
  title.textContent = job.title || "Untitled role";

  const jobId = document.createElement("span");
  jobId.className = "job-id";
  jobId.textContent = job.id || "";

  header.append(title, jobId);

  const company = document.createElement("p");
  company.className = "job-company";
  company.textContent = job.company || "";

  const meta = document.createElement("div");
  meta.className = "job-meta";

  if (job.city) {
    const cityBadge = document.createElement("span");
    cityBadge.className = "badge";
    cityBadge.textContent = job.city;
    meta.appendChild(cityBadge);
  }

  if (job.experience) {
    const expBadge = document.createElement("span");
    expBadge.className = "badge badge-muted";
    expBadge.textContent = job.experience;
    meta.appendChild(expBadge);
  }

  const footer = document.createElement("div");
  footer.className = "job-footer";

  const posted = document.createElement("span");
  posted.textContent = job.posted_on ? `Posted ${job.posted_on}` : "";
  footer.appendChild(posted);

  if (job.url && isSafeHttpUrl(job.url)) {
    const link = document.createElement("a");
    link.className = "job-link";
    link.href = job.url;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    link.textContent = "View post";
    footer.appendChild(link);
  }

  card.append(header, company, meta, footer);
  return card;
}

function renderJobs(jobs) {
  jobsGrid.innerHTML = "";
  const count = jobs.length;
  jobCount.textContent = `${count} ${count === 1 ? "job" : "jobs"} found`;

  if (count === 0) {
    setStatus("No matching jobs found. Try adjusting or clearing your filters.");
    return;
  }

  setStatus("");
  const fragment = document.createDocumentFragment();
  for (const job of jobs) {
    fragment.appendChild(createJobCard(job));
  }
  jobsGrid.appendChild(fragment);
}

async function fetchJobs() {
  if (activeController) {
    activeController.abort();
  }
  activeController = new AbortController();

  jobCount.textContent = "Loading jobs…";
  jobsGrid.innerHTML = "";
  setStatus("Loading jobs…");

  try {
    const response = await fetch(buildJobsUrl(), {
      signal: activeController.signal,
    });
    if (!response.ok) {
      throw new Error(`Request failed (${response.status})`);
    }
    const jobs = await response.json();
    updateCityOptions(jobs);
    renderJobs(jobs);
  } catch (err) {
    if (err.name === "AbortError") return;
    jobCount.textContent = "Unable to load jobs";
    setStatus(`Failed to load jobs: ${err.message}`, true);
  }
}

searchInput.addEventListener("input", () => {
  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(fetchJobs, 250);
});

citySelect.addEventListener("change", fetchJobs);
fresherCheckbox.addEventListener("change", fetchJobs);

clearBtn.addEventListener("click", () => {
  clearTimeout(debounceTimer);
  searchInput.value = "";
  citySelect.value = "";
  fresherCheckbox.checked = true;
  fetchJobs();
});

document.addEventListener("DOMContentLoaded", fetchJobs);
