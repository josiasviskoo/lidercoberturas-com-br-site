/* Lider Coberturas — interações simples */
(function () {
  // Aberto direto do arquivo (sem servidor): links de pasta precisam apontar para o index.html
  if (location.protocol === 'file:') {
    document.querySelectorAll('a[href]').forEach(function (a) {
      var h = a.getAttribute('href');
      if (/^(https?:|mailto:|tel:|#)/.test(h)) return;
      if (h === './' || h === '' ) a.setAttribute('href', 'index.html');
      else if (/\/$/.test(h)) a.setAttribute('href', h + 'index.html');
    });
  }

  // Menu do celular
  var botao = document.querySelector('.botao-menu');
  var menu = document.getElementById('menu');
  if (botao && menu) {
    botao.addEventListener('click', function () {
      var aberto = menu.classList.toggle('aberto');
      botao.setAttribute('aria-expanded', aberto ? 'true' : 'false');
    });
  }

  // Vídeo de fundo da home: só carrega depois da página abrir.
  // Quem pediu menos movimento ou economia de dados continua vendo a foto.
  var fundo = document.querySelector('.hero-video');
  var pausa = document.querySelector('.hero-pausa');
  var semMovimento = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var economia = navigator.connection && navigator.connection.saveData;
  if (fundo && pausa && !semMovimento && !economia) {
    var iniciar = function () {
      fundo.muted = true;
      fundo.addEventListener('playing', function () { fundo.classList.add('tocando'); pausa.hidden = false; });
      fundo.src = fundo.getAttribute('data-src');
      var p = fundo.play();
      if (p && p.catch) p.catch(function () { /* navegador bloqueou: fica a foto */ });
    };
    if (document.readyState === 'complete') iniciar();
    else window.addEventListener('load', iniciar);
    pausa.addEventListener('click', function () {
      if (fundo.paused) { fundo.play(); pausa.textContent = 'Pausar vídeo'; }
      else { fundo.pause(); pausa.textContent = 'Continuar vídeo'; }
    });
  }

  // Ampliar fotos da galeria
  var visor = document.querySelector('.visor');
  if (visor && typeof visor.showModal === 'function') {
    var vImg = visor.querySelector('img');
    var vTxt = visor.querySelector('p');
    document.querySelectorAll('[data-grande]').forEach(function (b) {
      b.addEventListener('click', function () {
        var img = b.querySelector('img');
        vImg.src = b.getAttribute('data-grande');
        vImg.alt = img ? img.alt : '';
        vTxt.textContent = img ? img.alt : '';
        visor.showModal();
      });
    });
    visor.querySelector('.visor-fechar').addEventListener('click', function () { visor.close(); });
    visor.addEventListener('click', function (e) { if (e.target === visor) visor.close(); });
  }

  // Medição dos cliques no WhatsApp e no telefone
  function medir(tipo) {
    try {
      if (window.fbq) fbq('track', 'Contact', { canal: tipo });
      if (window.gtag) {
        gtag('event', 'contato_' + tipo);
        if (window.LIDER_CONVERSAO) gtag('event', 'conversion', { send_to: window.LIDER_CONVERSAO, value: 1.0, currency: 'BRL' });
      }
    } catch (e) { /* sem medição, sem problema */ }
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a');
    if (!a) return;
    if (a.hasAttribute('data-whats')) medir('whatsapp');
    else if (a.href.indexOf('tel:') === 0) medir('telefone');
  });

  // Formulário de orçamento: monta a mensagem e abre no WhatsApp
  var form = document.getElementById('form-orcamento');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var nome = form.nome.value.trim();
      if (!nome) {
        form.nome.focus();
        form.nome.setAttribute('aria-invalid', 'true');
        return;
      }
      var linhas = [
        'Olá, Everton! Vim pelo site da Lider Coberturas e gostaria de um orçamento.',
        'Nome: ' + nome
      ];
      if (form.empresa.value.trim()) linhas.push('Empresa/fazenda: ' + form.empresa.value.trim());
      if (form.cidade.value.trim()) linhas.push('Cidade: ' + form.cidade.value.trim());
      linhas.push('Preciso de: ' + form.tipo.value);
      if (form.mensagem.value.trim()) linhas.push('Detalhes: ' + form.mensagem.value.trim());
      medir('formulario');
      window.open('https://wa.me/5516981760035?text=' + encodeURIComponent(linhas.join('\n')), '_blank', 'noopener');
    });
  }
})();
