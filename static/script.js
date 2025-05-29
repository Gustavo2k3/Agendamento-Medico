// Navegação entre abas
document.querySelectorAll('.tab-button').forEach(button => {
  button.addEventListener('click', () => {
    document.querySelectorAll('.tab-button').forEach(btn => btn.classList.remove('active'));
    document.querySelectorAll('.tab-content').forEach(tab => tab.classList.remove('active'));

    button.classList.add('active');
    document.getElementById(button.dataset.tab).classList.add('active');
  });
});

// Carregar pacientes e médicos nos selects
async function carregarDados() {
  const pacienteSelect = document.getElementById('pacienteSelect');
  const medicoSelect = document.getElementById('medicoSelect');

  const pacientes = await fetch('/pacientes').then(r => r.json());
  const medicos = await fetch('/medicos').then(r => r.json());

  pacienteSelect.innerHTML = pacientes.map(p => `<option value="${p.id}">${p.nome} (ID: ${p.id})</option>`).join('');
  medicoSelect.innerHTML = medicos.map(m => `<option value="${m.id}">${m.nome} (ID: ${m.id})</option>`).join('');
}

carregarDados();

// Enviar agendamento
document.getElementById('consulta-form').addEventListener('submit', async e => {
  e.preventDefault();
  const data = document.getElementById('dataConsulta').value;
  const paciente_id = document.getElementById('pacienteSelect').value;
  const medico_id = document.getElementById('medicoSelect').value;
  const observacoes = document.getElementById('observacoesConsulta').value;

  const response = await fetch('/consultas', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ data, paciente_id, medico_id, observacoes })
  });

  const result = await response.json();
  document.getElementById('consultaMensagem').textContent = 'Consulta agendada com sucesso!';
  document.getElementById('consulta-form').reset();
});

// Enviar novo paciente
document.getElementById('paciente-form').addEventListener('submit', async e => {
  e.preventDefault();
  const nome = document.getElementById('nomePaciente').value;
  const email = document.getElementById('emailPaciente').value;
  const telefone = document.getElementById('telefonePaciente').value;
  const data_nascimento = document.getElementById('dataNascimentoPaciente').value;

  await fetch('/pacientes', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ nome, email, telefone, data_nascimento  })
  });

  document.getElementById('pacienteMensagem').textContent = 'Paciente cadastrado com sucesso!';
  document.getElementById('paciente-form').reset();

  // Recarrega pacientes no select
  carregarDados();
});

// Carregar especialidades no select de médicos
async function carregarEspecialidades() {
  const especialidadeSelect = document.getElementById('especialidadeSelect');
  const especialidades = await fetch('/especialidades').then(r => r.json());

  especialidadeSelect.innerHTML = especialidades.map(e => 
    `<option value="${e.id}">${e.nome}</option>`
  ).join('');
}

carregarEspecialidades();

// Enviar nova especialidade
document.getElementById('especialidade-form').addEventListener('submit', async e => {
  e.preventDefault();
  const nome = document.getElementById('nomeEspecialidade').value;

  await fetch('/especialidades', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ nome })
  });

  document.getElementById('especialidadeMensagem').textContent = 'Especialidade cadastrada com sucesso!';
  document.getElementById('especialidade-form').reset();

  // Atualiza select de médicos
  carregarEspecialidades();
});

// Enviar novo médico
document.getElementById('medico-form').addEventListener('submit', async e => {
  e.preventDefault();
  const nome = document.getElementById('nomeMedico').value;
  const crm = document.getElementById('crmMedico').value;
  const especialidade_id = document.getElementById('especialidadeSelect').value;

  await fetch('/medicos', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ nome, crm, especialidade_id })
  });

  document.getElementById('medicoMensagem').textContent = 'Médico cadastrado com sucesso!';
  document.getElementById('medico-form').reset();

  // Atualiza médicos no select de agendamento
  carregarDados();
});

