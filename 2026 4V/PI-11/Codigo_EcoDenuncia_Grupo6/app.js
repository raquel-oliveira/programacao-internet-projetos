// ===== 1. Configuração do Supabase =====
const SUPABASE_URL = "https://aogkfpvftnhjccofwhwv.supabase.co";
const SUPABASE_ANON_KEY = "sb_publishable_ZQvJDVGX94vxHphCPMiMLQ_dBvoFBvs";
const supabaseClient = supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);

// ===== 2. Variáveis e funções auxiliares =====
const $ = (id) => document.getElementById(id);

// Cada status e a classe CSS que define a cor dele
const STATUS = { "Recebida": "received", "Em análise": "analysis", "Resolvida": "resolved" };
const MAX_PHOTO_SIZE = 1200000; // cerca de 1,2 MB

let reports = [];      // denúncias vindas do banco
let coords = null;     // localização do usuário (não aparece na tela)
let isAdmin = false;
let loadFailed = false;
let myData = null;     // CPF e celular usados em "Minhas denúncias"

// Troca caracteres especiais para ninguém inserir HTML pelo formulário
function escapeHTML(value) {
  const symbols = { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" };
  return String(value || "").replace(/[&<>"']/g, (char) => symbols[char]);
}

// Data de hoje no formato AAAA-MM-DD, usando o horário do computador
function today() {
  return new Date().toLocaleDateString("en-CA");
}

// Datas no formato brasileiro (DD/MM/AAAA)
function formatDate(dateTime) {
  return new Date(dateTime).toLocaleDateString("pt-BR");
}

// Para datas sem horário: só inverte AAAA-MM-DD, evitando erro de fuso
function formatDay(day) {
  return day.slice(0, 10).split("-").reverse().join("/");
}

// Tira pontos, traços, parênteses e espaços
function onlyDigits(text) {
  return text.replace(/\D/g, "");
}

// Confere os dois dígitos verificadores do CPF
function isValidCpf(cpf) {
  // precisa ter 11 números e não pode ser tudo repetido (ex.: 11111111111)
  if (cpf.length !== 11 || /^(\d)\1{10}$/.test(cpf)) return false;

  for (const size of [9, 10]) {
    let sum = 0;
    for (let i = 0; i < size; i++) sum += Number(cpf[i]) * (size + 1 - i);
    const digit = (sum * 10) % 11 % 10;
    if (digit !== Number(cpf[size])) return false;
  }
  return true;
}

function showMessage(id, text, isError = false) {
  $(id).textContent = text;
  $(id).classList.toggle("error", isError);
}

// ===== 3. Buscar as denúncias no banco =====
async function loadReports() {
  const { data, error } = await supabaseClient
    .from("reports")
    .select("*")
    .order("created_at", { ascending: false });

  loadFailed = Boolean(error);
  if (error) console.error("Erro ao carregar:", error);
  else reports = data;

  renderAll();
}

// ===== 4. Mostrar os dados na tela =====
function renderAll() {
  renderStats();
  renderReports();
  if (isAdmin) renderAdmin();
}

function countByStatus(status) {
  return reports.filter((report) => report.status === status).length;
}

function renderStats() {
  const resolved = countByStatus("Resolvida");
  $("totalReports").textContent = reports.length;
  $("openReports").textContent = reports.length - resolved;
  $("resolvedReports").textContent = resolved;
}

// Monta o HTML de um cartão (com botão de excluir em "Minhas denúncias")
function reportCard(report, canDelete = false) {
  const deleteButton = canDelete
    ? `<button type="button" class="btn btn-danger" data-my-id="${report.id}">Excluir minha denúncia</button>`
    : "";
  const photo = report.photo_url
    ? `<img class="report-photo" src="${escapeHTML(report.photo_url)}" alt="Foto da denúncia" loading="lazy">`
    : "";
  const observed = report.date_observed
    ? `Observada em ${formatDay(report.date_observed)} • `
    : "";

  return `
    <article class="report-card">
      ${photo}
      <div class="report-body">
        <div class="report-header">
          <span class="report-category">${escapeHTML(report.category)}</span>
          <span class="status ${STATUS[report.status] || ""}">${escapeHTML(report.status)}</span>
        </div>
        <h3>${escapeHTML(report.title)}</h3>
        <p class="report-place">📍 ${escapeHTML(report.location)} — ${escapeHTML(report.neighborhood)}</p>
        <p class="muted">${escapeHTML(report.description || "Sem descrição adicional.")}</p>
        <small class="report-date">${observed}Registrada em ${formatDate(report.created_at)}</small>
        ${deleteButton}
      </div>
    </article>`;
}

function renderReports() {
  const query = $("searchReports").value.trim().toLowerCase();
  const status = $("statusFilter").value;

  const filtered = reports.filter((report) => {
    const text = `${report.title} ${report.neighborhood} ${report.location} ${report.category}`.toLowerCase();
    return text.includes(query) && (status === "" || report.status === status);
  });

  $("reportsList").innerHTML = filtered.map((report) => reportCard(report)).join("");

  // Escolhe a mensagem de acordo com a situação
  let message = "";
  if (loadFailed) message = "Não foi possível carregar as denúncias. Verifique sua internet e recarregue a página.";
  else if (reports.length === 0) message = "Ainda não há denúncias. Seja a primeira pessoa a registrar uma ocorrência.";
  else if (filtered.length === 0) message = "Nenhuma denúncia encontrada com esse filtro.";

  $("emptyReports").textContent = message;
  $("emptyReports").classList.toggle("hidden", message === "");
}

function renderAdmin() {
  // Resumo com a quantidade de cada status
  $("adminSummary").innerHTML = Object.keys(STATUS)
    .map((status) => `<div class="status ${STATUS[status]}"><strong>${countByStatus(status)}</strong> ${status}</div>`)
    .join("");

  if (reports.length === 0) {
    $("adminReports").innerHTML = `<p class="empty-state">Nenhuma denúncia para mostrar.</p>`;
    return;
  }

  $("adminReports").innerHTML = reports.map((report) => `
    <div class="admin-row">
      <div>
        <strong>${escapeHTML(report.title)}</strong>
        <small>${escapeHTML(report.location)} — ${escapeHTML(report.neighborhood)}</small>
        <small>${escapeHTML(report.category)} • ${formatDate(report.created_at)}</small>
      </div>
      <select aria-label="Status de ${escapeHTML(report.title)}" data-status-id="${report.id}">
        ${Object.keys(STATUS).map((status) =>
          `<option ${status === report.status ? "selected" : ""}>${status}</option>`).join("")}
      </select>
      <button type="button" class="btn btn-danger" data-delete-id="${report.id}">Excluir</button>
    </div>`).join("");
}

// ===== 5. Localização =====
function resetLocation() {
  coords = null;
  $("getLocation").textContent = "📍 Usar minha localização";
  showMessage("locationMessage", "Opcional. Preenche o endereço automaticamente.");
}

// Pergunta ao OpenStreetMap qual é o endereço dessas coordenadas
async function findAddress(latitude, longitude) {
  const url = "https://nominatim.openstreetmap.org/reverse?format=jsonv2&zoom=18&addressdetails=1" +
    `&accept-language=pt-BR&lat=${latitude}&lon=${longitude}`;

  const response = await fetch(url);
  if (!response.ok) throw new Error("Serviço de endereço indisponível.");

  const address = (await response.json()).address || {};
  const street = [address.road, address.house_number].filter(Boolean).join(", ");
  const city = address.city || address.town || address.village || "";

  return {
    location: street ? [street, city].filter(Boolean).join(" - ") : "",
    neighborhood: address.suburb || address.neighbourhood || address.quarter || address.city_district || ""
  };
}

// Preenche um campo só se estiver vazio, para não apagar o que a pessoa digitou
function fillIfEmpty(id, value) {
  const field = $(id);
  if (!value || field.value.trim() !== "") return false;
  field.value = value.slice(0, field.maxLength);
  return true;
}

$("getLocation").addEventListener("click", () => {
  if (!navigator.geolocation) {
    showMessage("locationMessage", "Este navegador não oferece geolocalização.", true);
    return;
  }

  showMessage("locationMessage", "Buscando sua localização...");
  $("getLocation").disabled = true; // evita vários pedidos seguidos

  navigator.geolocation.getCurrentPosition(
    async (position) => {
      coords = position.coords;
      $("getLocation").textContent = "✓ Localização adicionada";
      showMessage("locationMessage", "Procurando o endereço...");

      try {
        const address = await findAddress(coords.latitude, coords.longitude);
        const filledLocation = fillIfEmpty("reportLocation", address.location);
        const filledNeighborhood = fillIfEmpty("reportNeighborhood", address.neighborhood);

        showMessage("locationMessage", filledLocation || filledNeighborhood
          ? "Endereço sugerido. Confira e complete antes de enviar."
          : "Localização adicionada. Confira ou digite o endereço.");
      } catch (error) {
        console.error(error);
        showMessage("locationMessage", "Localização adicionada, mas digite o endereço.", true);
      }
      $("getLocation").disabled = false;
    },
    () => {
      showMessage("locationMessage", "Não foi possível obter a localização. Verifique a permissão.", true);
      $("getLocation").disabled = false;
    },
    { enableHighAccuracy: true, timeout: 10000 }
  );
});

// ===== 6. Enviar uma nova denúncia =====

// Envia a foto para o Storage e devolve o endereço (URL) dela
async function uploadPhoto(file) {
  if (!file.type.startsWith("image/")) throw new Error("Selecione um arquivo de imagem.");
  if (file.size > MAX_PHOTO_SIZE) throw new Error("A imagem deve ter até 1,2 MB.");

  const extension = file.name.split(".").pop();
  const fileName = `${Date.now()}.${extension}`;
  const bucket = supabaseClient.storage.from("report-photos");

  const { error } = await bucket.upload(fileName, file);
  if (error) throw new Error("Erro ao enviar a imagem: " + error.message);

  return bucket.getPublicUrl(fileName).data.publicUrl;
}

$("reportForm").addEventListener("submit", async (event) => {
  event.preventDefault(); // não recarrega a página

  const button = event.target.querySelector('button[type="submit"]');
  button.disabled = true;
  button.textContent = "Enviando...";
  showMessage("formMessage", "");

  try {
    // Confere os dados pessoais antes de enviar qualquer coisa
    const cpf = onlyDigits($("personCpf").value);
    const phone = onlyDigits($("personPhone").value);
    if (!isValidCpf(cpf)) throw new Error("CPF inválido. Confira os números.");
    if (phone.length !== 11) throw new Error("Digite o celular com DDD (11 números).");

    const file = $("reportPhoto").files[0];
    const photoUrl = file ? await uploadPhoto(file) : "";

    // A função do banco salva a pessoa e a denúncia já ligadas
    const { error } = await supabaseClient.rpc("criar_denuncia", {
      p_nome: $("personName").value.trim(),
      p_cpf: cpf,
      p_celular: phone,
      p_denuncia: {
        title: $("reportTitle").value.trim(),
        category: $("reportCategory").value,
        location: $("reportLocation").value.trim(),
        neighborhood: $("reportNeighborhood").value.trim(),
        date_observed: $("reportDate").value || null,
        description: $("reportDescription").value.trim(),
        latitude: coords ? coords.latitude.toFixed(6) : null,
        longitude: coords ? coords.longitude.toFixed(6) : null,
        photo_url: photoUrl
      }
    });

    if (error) throw new Error("Erro ao salvar a denúncia: " + error.message);

    // Deu certo: limpa o formulário e atualiza a lista
    $("reportForm").reset();
    $("reportDate").value = today();
    resetLocation();
    showMessage("formMessage", "Denúncia registrada com sucesso! Obrigado por contribuir.");
    await loadReports();
    $("denuncias").scrollIntoView();
  } catch (error) {
    showMessage("formMessage", error.message, true);
  } finally {
    button.disabled = false;
    button.textContent = "Enviar denúncia";
  }
});

// ===== 7. Busca e filtro =====
$("searchReports").addEventListener("input", renderReports);
$("statusFilter").addEventListener("change", renderReports);

// ===== 8. Minhas denúncias =====
async function loadMyReports() {
  const { data, error } = await supabaseClient.rpc("minhas_denuncias", myData);

  if (error) {
    console.error(error);
    $("myReports").innerHTML = "";
    showMessage("myMessage", "Não foi possível buscar suas denúncias.", true);
    return;
  }

  $("myReports").innerHTML = data.map((report) => reportCard(report, true)).join("");
  showMessage("myMessage", data.length ? "" : "Nenhuma denúncia encontrada para esses dados.");
}

$("myForm").addEventListener("submit", async (event) => {
  event.preventDefault();
  myData = {
    p_cpf: onlyDigits($("myCpf").value),
    p_celular: onlyDigits($("myPhone").value)
  };
  showMessage("myMessage", "Buscando...");
  await loadMyReports();
});

// "Limpar" apaga os dados e a lista (útil em computador compartilhado)
$("myForm").addEventListener("reset", () => {
  myData = null;
  $("myReports").innerHTML = "";
  showMessage("myMessage", "");
});

$("myReports").addEventListener("click", async (event) => {
  const id = event.target.dataset.myId;
  if (!id || !confirm("Deseja excluir esta denúncia permanentemente?")) return;

  const { data, error } = await supabaseClient.rpc("excluir_minha_denuncia", { ...myData, p_id: id });

  if (error || !data) {
    console.error(error);
    showMessage("myMessage", "Não foi possível excluir a denúncia.", true);
    return;
  }

  await loadReports();   // atualiza a lista pública e os indicadores
  await loadMyReports(); // atualiza a lista da pessoa
  showMessage("myMessage", "Denúncia excluída.");
});

// ===== 9. Área administrativa =====

// Mostra o login ou o painel, dependendo se o usuário já entrou
function showAdminView() {
  $("adminLoginView").classList.toggle("hidden", isAdmin);
  $("adminDashboard").classList.toggle("hidden", !isAdmin);
  showMessage("adminMessage", "");
  if (isAdmin) renderAdmin();
}

$("adminOpen").addEventListener("click", () => {
  showAdminView();
  $("adminModal").showModal();
});

$("adminClose").addEventListener("click", () => $("adminModal").close());

// Clicar fora da janela também fecha
$("adminModal").addEventListener("click", (event) => {
  if (event.target === $("adminModal")) $("adminModal").close();
});

// Login apenas de demonstração (não é seguro, ver README)
$("adminLoginForm").addEventListener("submit", (event) => {
  event.preventDefault();
  isAdmin = $("adminUser").value === "admin" && $("adminPassword").value === "admin123";
  showMessage("loginMessage", isAdmin ? "" : "Usuário ou senha inválidos.", !isAdmin);
  showAdminView();
});

$("adminLogout").addEventListener("click", () => {
  isAdmin = false;
  $("adminPassword").value = "";
  showAdminView();
});

// Mostra o resultado de uma alteração e recarrega a lista.
// Se o Supabase bloquear a ação, ele pode não dar erro e voltar uma lista vazia.
async function finishAdminAction({ data, error }, successText) {
  const failed = error || data.length === 0;
  if (failed) console.error("Alteração não realizada:", error);
  await loadReports();
  showMessage("adminMessage", failed ? "Não foi possível fazer a alteração." : successText, Boolean(failed));
}

// Mudar o status
$("adminReports").addEventListener("change", async (event) => {
  const id = event.target.dataset.statusId;
  if (!id) return;

  const result = await supabaseClient
    .from("reports")
    .update({ status: event.target.value })
    .eq("id", id)
    .select();

  await finishAdminAction(result, "Status atualizado.");
});

// Excluir
$("adminReports").addEventListener("click", async (event) => {
  const id = event.target.dataset.deleteId;
  if (!id || !confirm("Deseja excluir esta denúncia permanentemente?")) return;

  const result = await supabaseClient.from("reports").delete().eq("id", id).select();

  await finishAdminAction(result, "Denúncia excluída.");
});

// ===== 10. Início =====
$("reportDate").value = today();
loadReports();
