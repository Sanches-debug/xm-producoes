/* XM Produções — comportamento do site (menu, WhatsApp, filtros, formulário) */
(function () {
  "use strict";
  var cfg = window.XM_CONFIG || {};
  var temWhats = /^\d{10,15}$/.test(cfg.whatsapp || "");

  function linkWhats(texto) {
    return "https://wa.me/" + cfg.whatsapp + "?text=" + encodeURIComponent(texto || cfg.mensagemWhatsapp || "");
  }

  // Botões de WhatsApp: com número, abrem a conversa; sem número, levam à página de contato.
  document.querySelectorAll("[data-whatsapp]").forEach(function (el) {
    if (temWhats) {
      el.href = linkWhats(el.getAttribute("data-whatsapp") || cfg.mensagemWhatsapp);
      el.target = "_blank";
      el.rel = "noopener";
    } else {
      el.href = "contato.html";
    }
  });

  // Textos de contato (número, e-mail)
  document.querySelectorAll("[data-contato]").forEach(function (el) {
    var tipo = el.getAttribute("data-contato");
    if (tipo === "whatsapp" && temWhats) {
      var n = cfg.whatsapp.replace(/^55/, "");
      el.textContent = "(" + n.slice(0, 2) + ") " + n.slice(2, n.length - 4) + "-" + n.slice(-4);
      if (el.tagName === "A") el.href = linkWhats();
    } else if (tipo === "email" && cfg.email) {
      el.textContent = cfg.email;
      if (el.tagName === "A") el.href = "mailto:" + cfg.email;
    }
  });

  // Redes sociais: mostra só as que têm link
  document.querySelectorAll("[data-rede]").forEach(function (el) {
    var url = cfg[el.getAttribute("data-rede")];
    var item = el.closest("li") || el;
    if (url) { el.href = url; el.target = "_blank"; el.rel = "noopener"; item.hidden = false; }
    else { item.hidden = true; }
  });
  document.querySelectorAll("[data-redes-vazio]").forEach(function (el) {
    var alguma = ["instagram", "tiktok", "youtube", "twitch"].some(function (r) { return cfg[r]; });
    el.hidden = alguma;
  });

  // Menu do celular
  var botao = document.querySelector(".menu-botao");
  var menu = document.getElementById("menu");
  if (botao && menu) {
    botao.addEventListener("click", function () {
      var aberto = menu.classList.toggle("aberto");
      botao.setAttribute("aria-expanded", aberto ? "true" : "false");
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && menu.classList.contains("aberto")) {
        menu.classList.remove("aberto");
        botao.setAttribute("aria-expanded", "false");
        botao.focus();
      }
    });
  }

  // Filtros do portfólio
  var filtros = document.querySelectorAll(".filtro");
  filtros.forEach(function (f) {
    f.addEventListener("click", function () {
      var tipo = f.getAttribute("data-filtro");
      filtros.forEach(function (o) { o.setAttribute("aria-pressed", o === f ? "true" : "false"); });
      document.querySelectorAll(".trabalho").forEach(function (t) {
        t.hidden = !(tipo === "todos" || (t.getAttribute("data-tipo") || "").split(" ").indexOf(tipo) > -1);
      });
    });
  });

  // Formulário de contato: monta a mensagem e abre o WhatsApp (site estático, sem servidor)
  var form = document.getElementById("form-contato");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var d = new FormData(form);
      var aviso = document.getElementById("form-retorno");
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var texto =
        "Oi, XM! Vim pelo site.\n\n" +
        "Nome: " + d.get("nome") + "\n" +
        (d.get("empresa") ? "Empresa: " + d.get("empresa") + "\n" : "") +
        "WhatsApp: " + d.get("telefone") + "\n" +
        "Interesse: " + d.get("servico") + "\n\n" +
        d.get("mensagem");
      if (temWhats) {
        window.open(linkWhats(texto), "_blank", "noopener");
        aviso.textContent = "Recebemos! Logo a gente te chama.";
      } else {
        aviso.textContent = "Quase lá! O envio pelo WhatsApp é ativado assim que nosso número entrar no site.";
      }
      aviso.hidden = false;
      aviso.focus();
    });
  }

  // Ano no rodapé
  document.querySelectorAll("[data-ano]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
