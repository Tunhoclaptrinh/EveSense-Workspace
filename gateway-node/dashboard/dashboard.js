/* eslint-env browser */
(() => {
  const byId = id => document.getElementById(id);
  const message = byId('message');
  const loginOptions = byId('login-options');
  const googleLogin = byId('google-login');
  const adminKeyForm = byId('admin-key-form');
  const adminKey = byId('admin-key');
  const management = byId('management');
  if (document.body.dataset.mode === 'preview') {
    message.textContent = 'Bản xem trước đã chạy. Cấu hình Gateway HTTPS và Google OAuth để bắt đầu quản lý thiết bị.';
    return;
  }
  if (location.protocol !== 'https:') {
    message.textContent = 'Mở trang này qua URL HTTPS của Gateway để đăng nhập.';
    return;
  }
  const base = location.pathname.replace(/\/dashboard$/, '');
  const initialWorkflow = new URLSearchParams(location.search).get('workflow');
  const appLogin = new URLSearchParams({ base: location.origin + base });
  if (initialWorkflow) appLogin.set('workflow', initialWorkflow);
  byId('app-sign-in').href = 'evesense://auth/dashboard-login?' + appLogin.toString();
  const attemptKey = 'evesense.dashboard.google:' + base;
  let token = '';
  let busy = false;
  let workflows = [];
  let workflowBase = base;
  let editingWorkflow;
  loginOptions.hidden = false;
  const dialog = byId('confirm');
  byId('cancel-action').addEventListener('click', () => dialog.close('cancel'));
  byId('confirm-action').addEventListener('click', () => dialog.close('confirm'));

  function confirmAction(question) {
    byId('confirm-text').textContent = question;
    dialog.returnValue = '';
    return new Promise(resolve => {
      dialog.addEventListener('close', () => resolve(dialog.returnValue === 'confirm'), { once: true });
      dialog.showModal();
    });
  }

  async function request(path, body, requestBase = base) {
    const response = await fetch(requestBase + '/v1/' + path, {
      method: body ? 'POST' : 'GET',
      redirect: 'error',
      credentials: 'omit',
      headers: { Authorization: 'Bearer ' + token, 'Content-Type': 'application/json' },
      body: body ? JSON.stringify(body) : undefined,
      signal: AbortSignal.timeout(10000),
    });
    if (response.status === 401 || response.status === 403) {
      showSignedOut();
      throw new Error('Phiên quản trị hết hạn hoặc tài khoản chưa có quyền quản trị Gateway.');
    }
    const data = await response.json();
    if (!response.ok) {
      if (data.message === 'gmailRequired' || data.message === 'emailRequired') throw new Error('Nhập đúng địa chỉ Gmail của người được mời.');
      if (data.message === 'invalidWorkflow') throw new Error('Nhập tên workflow và một webhook HTTPS công khai hợp lệ.');
      throw new Error(data.message === 'membershipBlocked'
        ? 'Email này đang bị chặn.' : 'Gateway chưa thực hiện được thao tác. Hãy tải lại danh sách và thử lại.');
    }
    return data;
  }

  async function run(task) {
    if (busy) return;
    busy = true;
    byId('workflow').disabled = true;
    message.textContent = 'Đang kết nối…';
    try {
      await task();
      message.textContent = '';
    } catch (error) {
      message.textContent = error.message;
    } finally {
      busy = false;
      byId('workflow').disabled = false;
    }
  }

  function action(container, title, path, body, confirmation) {
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = title;
    if (confirmation) button.dataset.danger = '';
    button.addEventListener('click', async () => {
      if (!busy && (!confirmation || await confirmAction(confirmation))) run(async () => {
        await request(path, body, workflowBase);
        await reload();
      });
    });
    container.append(button);
  }

  function text(container, value) {
    const row = document.createElement('p');
    row.textContent = value;
    container.append(row);
  }

  async function reload() {
    const response = await request('admin/devices', undefined, workflowBase);
    const devices = response.devices.filter(device => !device.memberBlocked);
    const roster = byId('accounts');
    roster.replaceChildren();
    const accounts = response.accounts ?? [];
    if (!accounts.length) text(roster, 'Chưa có tài khoản hoặc lời mời còn hiệu lực.');
    for (const account of accounts) {
      const row = document.createElement('article');
      text(row, account.email);
      text(row, `${account.invitations} lời mời · ${account.pending} chờ duyệt · ${account.approved} thiết bị được cấp quyền`);
      action(row, 'Gỡ quyền và lời mời', 'admin/members/remove-devices', { email: account.email },
        'Gỡ mọi thiết bị và lời mời của ' + account.email + ' trong workflow này?');
      roster.append(row);
    }
    const list = byId('devices');
    list.replaceChildren();
    if (!devices.length) text(list, 'Chưa có thiết bị hoặc yêu cầu.');
    for (const device of devices) {
      const row = document.createElement('article');
      const actions = document.createElement('div');
      actions.className = 'actions';
      const titles = { pending: 'Chờ duyệt', approved: 'Đã cấp quyền', denied: 'Đã từ chối', legacy: 'Cần ghép lại' };
      text(row, (device.deviceName || 'EveSense Mobile') + ' · ' + (device.revokedAt ? 'Đã thu hồi' : titles[device.status]));
      if (device.email) text(row, device.email);
      text(row, device.deviceId);
      if (!device.revokedAt && device.status === 'pending') {
        action(actions, 'Chấp nhận', 'admin/devices/decision', { deviceId: device.deviceId, action: 'approve' });
        action(actions, 'Từ chối', 'admin/devices/decision', { deviceId: device.deviceId, action: 'deny' }, 'Từ chối yêu cầu này?');
      }
      if (!device.revokedAt && device.status === 'approved') {
        action(actions, 'Thu hồi thiết bị', 'admin/devices/revoke', { deviceId: device.deviceId }, 'Thu hồi mã thiết bị ' + device.deviceId + '?');
      }
      if (device.email) action(actions, 'Trục xuất thành viên', 'admin/members/remove-devices',
        { email: device.email }, 'Xóa mọi thiết bị đã xác minh bằng ' + device.email + '? Bạn có thể mời lại email này.');
      row.append(actions);
      list.append(row);
    }
  }

  function showSignedOut() {
    token = '';
    management.hidden = true;
    loginOptions.hidden = false;
    byId('signed-in').textContent = '';
    showLoginMethod(false);
    byId('devices').replaceChildren();
    byId('accounts').replaceChildren();
    byId('sharing').hidden = true;
    byId('pairing-url').value = '';
    byId('pairing-qr-image').removeAttribute('src');
    byId('email').value = '';
    workflows = [];
    workflowBase = base;
    byId('workflow').replaceChildren();
    byId('workflow-dispatch').value = '';
    resetWorkflowForm();
  }

  function showLoginMethod(useKey) {
    adminKeyForm.hidden = !useKey;
    googleLogin.hidden = useKey;
    if (!useKey) adminKey.value = '';
  }

  function resetWorkflowForm() {
    editingWorkflow = undefined;
    byId('workflow-form').reset();
    byId('workflow-form').hidden = true;
  }

  function selectWorkflow(id) {
    const selected = workflows.find(workflow => workflow.id === id) ?? workflows[0];
    if (!selected) return;
    const endpoint = new URL(selected.dispatchUrl);
    const expectedBase = selected.id === 'default' ? base : base + '/workflows/' + selected.id;
    if (endpoint.origin !== location.origin || endpoint.pathname !== expectedBase + '/v1/tasks/dispatch') {
      throw new Error('Địa chỉ workflow không hợp lệ.');
    }
    workflowBase = expectedBase;
    byId('workflow').value = selected.id;
    byId('workflow-dispatch').value = selected.dispatchUrl;
    byId('edit-workflow').hidden = selected.id === 'default';
    byId('preapprove').checked = selected.id !== 'default';
    byId('sharing').hidden = true;
    byId('pairing-url').value = '';
    byId('pairing-qr-image').removeAttribute('src');
    byId('email').value = '';
    byId('devices').replaceChildren();
    byId('accounts').replaceChildren();
    resetWorkflowForm();
  }

  async function reloadWorkflows(id) {
    const result = await request('workflows');
    workflows = result.workflows;
    const select = byId('workflow');
    select.replaceChildren();
    for (const workflow of workflows) {
      const option = document.createElement('option');
      option.value = workflow.id;
      option.textContent = workflow.name;
      select.append(option);
    }
    selectWorkflow(id);
  }

  async function showManagement(identity) {
    await reloadWorkflows(initialWorkflow);
    await reload();
    byId('signed-in').textContent = identity;
    loginOptions.hidden = true;
    management.hidden = false;
  }

  async function acceptDashboardSession(result, identity) {
    if (result.status !== 'complete' || result.user?.owner !== true || !/^[\w-]{43}$/.test(result.token ?? '')) {
      throw new Error('Không mở được phiên quản trị. Vui lòng thử lại.');
    }
    token = result.token;
    await showManagement(identity);
  }

  byId('show-admin-key').addEventListener('click', () => {
    if (busy) return;
    showLoginMethod(true);
    message.textContent = '';
    adminKey.focus();
  });

  byId('back-to-google').addEventListener('click', () => {
    if (busy) return;
    showLoginMethod(false);
    message.textContent = '';
    byId('google-sign-in').focus();
  });

  adminKeyForm.addEventListener('submit', event => {
    event.preventDefault();
    if (busy) return;
    const key = adminKey.value.trim();
    adminKey.value = '';
    run(async () => {
      const result = await request('auth/dashboard/key', { key });
      if (result.status === 'disabled') throw new Error('Gateway chưa bật khóa quản trị.');
      if (result.status === 'busy') throw new Error('Có quá nhiều yêu cầu. Vui lòng đợi rồi thử lại.');
      if (result.status === 'failed') throw new Error('Khóa quản trị Gateway chưa đúng.');
      await acceptDashboardSession(result, 'Đã đăng nhập bằng khóa quản trị');
    });
  });

  byId('google-sign-in').addEventListener('click', () => run(async () => {
    const { handle, authorizationUrl } = await request('auth/google/start?return=dashboard', {});
    const next = new URL(authorizationUrl);
    if (next.origin !== 'https://accounts.google.com' || next.pathname !== '/o/oauth2/v2/auth' ||
        !/^[\w-]{43}$/.test(handle)) throw new Error('Không mở được trang đăng nhập Google.');
    sessionStorage.setItem(attemptKey, handle);
    location.assign(next.href);
  }));

  const callback = new URLSearchParams(location.search).get('google');
  const handoff = new URLSearchParams(location.hash.slice(1)).get('handoff');
  if (handoff !== null || callback) {
    history.replaceState(null, '', location.pathname + (initialWorkflow ? '?' + new URLSearchParams({ workflow: initialWorkflow }) : ''));
  }
  if (handoff !== null) {
    run(async () => {
      if (!/^[\w-]{43}$/.test(handoff)) throw new Error('Liên kết quản trị không hợp lệ.');
      const result = await request('auth/dashboard/finish', { code: handoff });
      if (result.status !== 'complete') throw new Error('Liên kết quản trị đã hết hạn. Hãy mở lại từ EveSense.');
      await acceptDashboardSession(result, result.user?.email ?? 'Quản trị Gateway');
    });
  } else if (callback) {
    run(async () => {
      const handle = sessionStorage.getItem(attemptKey);
      sessionStorage.removeItem(attemptKey);
      if (callback !== 'complete' || !/^[\w-]{43}$/.test(handle ?? '')) {
        throw new Error('Chưa hoàn tất đăng nhập Google. Hãy thử lại.');
      }
      const result = await request('auth/google/finish', { handle });
      if (result.status !== 'complete' || !/^[\w-]{43}$/.test(result.token ?? '')) {
        throw new Error('Phiên đăng nhập Google chưa sẵn sàng. Hãy thử lại.');
      }
      token = result.token;
      if (result.user?.owner !== true || typeof result.user.email !== 'string') {
        try { await request('auth/logout', {}); } finally { showSignedOut(); }
        throw new Error('Hãy chọn Gmail của chủ Gateway để quản lý thiết bị.');
      }
      await showManagement(result.user.email);
    });
  }

  byId('logout').addEventListener('click', () => run(async () => {
    try {
      await request('auth/logout', {});
    } finally {
      showSignedOut();
    }
  }));
  byId('workflow').addEventListener('change', () => run(async () => {
    selectWorkflow(byId('workflow').value);
    await reload();
  }));
  byId('copy-dispatch').addEventListener('click', () => run(async () => {
    await navigator.clipboard.writeText(byId('workflow-dispatch').value);
  }));
  byId('new-workflow').addEventListener('click', () => {
    if (busy) return;
    resetWorkflowForm();
    byId('workflow-form').hidden = false;
    byId('workflow-name').focus();
  });
  byId('edit-workflow').addEventListener('click', () => {
    if (busy) return;
    const selected = workflows.find(workflow => workflow.id === byId('workflow').value);
    if (!selected || selected.id === 'default') return;
    resetWorkflowForm();
    editingWorkflow = selected.id;
    byId('workflow-name').value = selected.name;
    byId('workflow-form').hidden = false;
    byId('workflow-webhook').focus();
  });
  byId('cancel-workflow').addEventListener('click', resetWorkflowForm);
  byId('workflow-form').addEventListener('submit', event => {
    event.preventDefault();
    run(async () => {
      const webhookKey = byId('workflow-key').value.trim();
      const { workflow } = await request('admin/workflows', { id: editingWorkflow,
        name: byId('workflow-name').value.trim(), webhookUrl: byId('workflow-webhook').value.trim(),
        webhookKey: webhookKey || undefined });
      await reloadWorkflows(workflow.id);
      await reload();
    });
  });
  byId('refresh').addEventListener('click', () => run(reload));
  byId('invite').addEventListener('submit', event => {
    event.preventDefault();
    run(async () => {
      byId('sharing').hidden = true;
      byId('pairing-qr').hidden = true;
      const image = byId('pairing-qr-image');
      image.removeAttribute('src');
      byId('pairing-url').value = '';
      const { pairingUrl, qrDataUrl } = await request('pair/invite', { email: byId('email').value.trim(),
        preapproved: byId('preapprove').checked }, workflowBase);
      byId('pairing-url').value = pairingUrl;
      if (typeof qrDataUrl === 'string' && /^data:image\/png;base64,[A-Za-z0-9+/]+=*$/.test(qrDataUrl)) {
        image.src = qrDataUrl;
        byId('pairing-qr').hidden = false;
      }
      byId('sharing').hidden = false;
    });
  });
  byId('copy').addEventListener('click', () => run(async () => {
    const input = byId('pairing-url');
    input.select();
    await navigator.clipboard.writeText(input.value);
  }));
})();
