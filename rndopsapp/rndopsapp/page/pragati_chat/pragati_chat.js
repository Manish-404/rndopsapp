// Pragati Chat - streaming chat UI for rndopsapp.chatbot_assistant.chat_stream
// Route: /app/pragati-chat
//
// - Replies stream in token by token and are rendered as Markdown while they arrive.
// - You can scroll freely while a reply streams: it follows new text only while you are at the
//   bottom; scroll up to read and a "Jump to latest" button appears.
// - Model output is never inserted as raw HTML: Markdown -> HTML -> allowlist sanitizer -> DOM.

(function () {
	const STYLE_ID = 'pragati-chat-style';
	const old = document.getElementById(STYLE_ID);
	if (old) old.remove(); // always use the latest CSS
	const style = document.createElement('style');
	style.id = STYLE_ID;
	style.textContent = `
		.pragati-chat { --pc-radius: 14px; max-width: 920px; margin: 0 auto; padding: 8px 12px 0; }
		.pragati-chat .pc-app { display: flex; flex-direction: column; height: calc(100vh - 120px); min-height: 480px;
			background: var(--card-bg); border: 1px solid var(--border-color); border-radius: 16px; overflow: hidden;
			box-shadow: var(--shadow-sm); }

		/* header */
		.pragati-chat .pc-header { display: flex; align-items: center; gap: 12px; padding: 12px 18px;
			border-bottom: 1px solid var(--border-color); }
		.pragati-chat .pc-avatar { flex: none; display: flex; align-items: center; justify-content: center;
			width: 36px; height: 36px; border-radius: 50%; color: #fff; font-weight: 600; font-size: 15px;
			background: linear-gradient(135deg, var(--primary) 0%, #7c5cff 100%); }
		.pragati-chat .pc-avatar.sm { width: 28px; height: 28px; font-size: 12px; }
		.pragati-chat .pc-title { font-weight: 600; font-size: 15px; line-height: 1.2; color: var(--heading-color, var(--text-color)); }
		.pragati-chat .pc-sub { font-size: 12px; color: var(--text-muted); display: flex; align-items: center; gap: 6px; }
		.pragati-chat .pc-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--green-500, #2ea44f); }
		.pragati-chat .pc-grow { flex: 1; }

		/* conversation */
		.pragati-chat .pc-scroll-wrap { position: relative; flex: 1; min-height: 0; }
		.pragati-chat .pc-scroll { height: 100%; overflow-y: auto; padding: 22px 18px 10px; }
		.pragati-chat .pc-inner { max-width: 760px; margin: 0 auto; }
		.pragati-chat .pc-msg { display: flex; gap: 12px; margin-bottom: 22px; animation: pc-in .18s ease-out; }
		.pragati-chat .pc-msg.user { justify-content: flex-end; }
		.pragati-chat .pc-bubble-user { max-width: 82%; padding: 9px 14px; white-space: pre-wrap; word-break: break-word;
			background: var(--primary); color: #fff; border-radius: 18px 18px 4px 18px; line-height: 1.45; }
		.pragati-chat .pc-body { flex: 1; min-width: 0; padding-top: 3px; }
		.pragati-chat .pc-actions { margin-top: 6px; display: flex; gap: 14px; font-size: 12px; opacity: 0; transition: opacity .15s; }
		.pragati-chat .pc-msg:hover .pc-actions, .pragati-chat .pc-msg:focus-within .pc-actions { opacity: 1; }
		@media (hover: none) { .pragati-chat .pc-actions { opacity: 1; } }
		.pragati-chat .pc-actions a { color: var(--text-muted); cursor: pointer; text-decoration: none; }
		.pragati-chat .pc-actions a:hover { color: var(--text-color); }
		.pragati-chat .pc-error { margin-top: 8px; padding: 8px 12px; border-radius: 8px; font-size: 13px;
			color: var(--red-600, #b42318); background: var(--red-50, rgba(217,45,32,.08)); border: 1px solid var(--red-200, rgba(217,45,32,.25)); }
		@keyframes pc-in { from { opacity: 0; transform: translateY(4px); } to { opacity: 1; transform: none; } }

		/* welcome / empty state */
		.pragati-chat .pc-welcome { text-align: center; padding: 6vh 8px 0; }
		.pragati-chat .pc-welcome .pc-avatar { width: 56px; height: 56px; font-size: 24px; margin: 0 auto 14px; }
		.pragati-chat .pc-welcome h3 { margin: 0 0 4px; font-size: 20px; font-weight: 600; }
		.pragati-chat .pc-welcome p { margin: 0 0 22px; color: var(--text-muted); }
		.pragati-chat .pc-chips { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; }
		.pragati-chat .pc-chip { border: 1px solid var(--border-color); background: var(--control-bg); color: var(--text-color);
			padding: 8px 14px; border-radius: 999px; font-size: 13px; cursor: pointer; transition: all .12s; }
		.pragati-chat .pc-chip:hover { border-color: var(--primary); color: var(--primary); background: var(--card-bg); }

		/* jump button */
		.pragati-chat .pc-jump { display: none; position: absolute; left: 50%; bottom: 12px; transform: translateX(-50%);
			padding: 5px 14px; border-radius: 999px; font-size: 12px; box-shadow: var(--shadow-md); z-index: 2; }

		/* composer */
		.pragati-chat .pc-composer-wrap { padding: 10px 18px 12px; border-top: 1px solid var(--border-color); }
		.pragati-chat .pc-composer { max-width: 760px; margin: 0 auto; display: flex; align-items: flex-end; gap: 8px;
			border: 1px solid var(--border-color); border-radius: var(--pc-radius); background: var(--control-bg);
			padding: 6px 6px 6px 14px; transition: border-color .12s, box-shadow .12s; }
		.pragati-chat .pc-composer:focus-within { border-color: var(--primary); box-shadow: 0 0 0 3px rgba(var(--primary-rgb, 80,100,240), .15); background: var(--card-bg); }
		.pragati-chat .pc-input { flex: 1; border: none; outline: none; resize: none; background: transparent; color: var(--text-color);
			font-size: 14px; line-height: 1.45; padding: 7px 0; max-height: 160px; min-height: 24px; box-shadow: none; }
		.pragati-chat .pc-send { flex: none; width: 36px; height: 36px; border: none; border-radius: 50%; color: #fff; cursor: pointer;
			display: flex; align-items: center; justify-content: center; background: var(--primary); transition: opacity .12s, background .12s; }
		.pragati-chat .pc-send:disabled { opacity: .35; cursor: default; }
		.pragati-chat .pc-send.stop { background: var(--red-500, #d92d20); }
		.pragati-chat .pc-hint { max-width: 760px; margin: 6px auto 0; text-align: center; font-size: 11px; color: var(--text-muted); }

		/* markdown content */
		.pragati-chat .pc-md { word-break: break-word; line-height: 1.6; font-size: 14px; }
		.pragati-chat .pc-md > *:first-child { margin-top: 0; }
		.pragati-chat .pc-md > *:last-child { margin-bottom: 0; }
		.pragati-chat .pc-md p { margin: 0 0 .7em; }
		.pragati-chat .pc-md ul, .pragati-chat .pc-md ol { margin: 0 0 .7em; padding-left: 1.5em; }
		.pragati-chat .pc-md li { margin: .15em 0; }
		.pragati-chat .pc-md li > p { margin: 0 0 .3em; }
		.pragati-chat .pc-md h1, .pragati-chat .pc-md h2, .pragati-chat .pc-md h3,
		.pragati-chat .pc-md h4, .pragati-chat .pc-md h5, .pragati-chat .pc-md h6 { font-size: 1.05em; font-weight: 600; margin: 1em 0 .4em; }
		.pragati-chat .pc-md code { background: rgba(127,127,127,.18); padding: .12em .4em; border-radius: 5px; font-size: .88em; }
		.pragati-chat .pc-md pre { position: relative; background: rgba(127,127,127,.13); padding: 12px 14px; border-radius: 10px;
			overflow-x: auto; margin: 0 0 .8em; border: 1px solid var(--border-color); }
		.pragati-chat .pc-md pre code { background: none; padding: 0; white-space: pre; font-size: .86em; }
		.pragati-chat .pc-md .pc-copy-code { position: absolute; top: 6px; right: 6px; font-size: 11px; padding: 2px 8px; border-radius: 6px;
			border: 1px solid var(--border-color); background: var(--card-bg); color: var(--text-muted); cursor: pointer; opacity: 0; transition: opacity .12s; }
		.pragati-chat .pc-md pre:hover .pc-copy-code { opacity: 1; }
		.pragati-chat .pc-md blockquote { margin: 0 0 .7em; padding: 0 0 0 .9em; border-left: 3px solid var(--border-color); color: var(--text-muted); }
		.pragati-chat .pc-md .pc-table-wrap { overflow-x: auto; margin: 0 0 .8em; border: 1px solid var(--border-color); border-radius: 8px; }
		.pragati-chat .pc-md table { border-collapse: collapse; font-size: .93em; width: 100%; }
		.pragati-chat .pc-md th, .pragati-chat .pc-md td { border-bottom: 1px solid var(--border-color); padding: 6px 12px; text-align: left; }
		.pragati-chat .pc-md tr:last-child td { border-bottom: none; }
		.pragati-chat .pc-md th { background: rgba(127,127,127,.1); font-weight: 600; }
		.pragati-chat .pc-md a { text-decoration: underline; }
		.pragati-chat .pc-md hr { margin: 1em 0; border-color: var(--border-color); }
		.pragati-chat .pc-dots span { display: inline-block; width: 6px; height: 6px; margin-right: 4px; border-radius: 50%;
			background: var(--text-muted); animation: pc-bounce 1.2s infinite ease-in-out; }
		.pragati-chat .pc-dots span:nth-child(2) { animation-delay: .2s; }
		.pragati-chat .pc-dots span:nth-child(3) { animation-delay: .4s; }
		@keyframes pc-bounce { 0%, 80%, 100% { opacity: .25; } 40% { opacity: 1; } }
	`;
	document.head.appendChild(style);
})();

// ---- Markdown -> sanitized DOM --------------------------------------------------------------

const PC_ALLOWED_TAGS = new Set([
	'P', 'BR', 'STRONG', 'B', 'EM', 'I', 'DEL', 'S', 'CODE', 'PRE', 'BLOCKQUOTE', 'UL', 'OL', 'LI',
	'H1', 'H2', 'H3', 'H4', 'H5', 'H6', 'TABLE', 'THEAD', 'TBODY', 'TR', 'TH', 'TD', 'A', 'HR', 'SPAN',
]);
// Removed together with their content; any other tag not allowed above is unwrapped (text kept).
const PC_DROP_TAGS = new Set([
	'SCRIPT', 'STYLE', 'IFRAME', 'OBJECT', 'EMBED', 'LINK', 'META', 'SVG', 'MATH', 'FORM', 'INPUT',
	'BUTTON', 'TEXTAREA', 'SELECT', 'IMG', 'VIDEO', 'AUDIO', 'CANVAS', 'TEMPLATE', 'NOSCRIPT',
]);

function pc_sanitize(html) {
	const doc = new DOMParser().parseFromString(html, 'text/html'); // inert: runs nothing, loads nothing
	const out = document.createDocumentFragment();

	(function walk(src, dst) {
		src.childNodes.forEach((node) => {
			if (node.nodeType === Node.TEXT_NODE) {
				dst.appendChild(document.createTextNode(node.nodeValue));
				return;
			}
			if (node.nodeType !== Node.ELEMENT_NODE) return;
			const tag = node.tagName;
			if (PC_DROP_TAGS.has(tag)) return;
			if (!PC_ALLOWED_TAGS.has(tag)) {
				walk(node, dst);
				return;
			}
			const el = document.createElement(tag.toLowerCase());
			if (tag === 'A') {
				const href = (node.getAttribute('href') || '').trim();
				if (/^(https?:|mailto:|#|\/(?!\/))/i.test(href)) {
					el.setAttribute('href', href);
					el.setAttribute('target', '_blank');
					el.setAttribute('rel', 'noopener noreferrer');
				}
			}
			if (tag === 'TH' || tag === 'TD') {
				const align = node.getAttribute('align');
				if (['left', 'right', 'center'].includes(align)) el.style.textAlign = align;
			}
			if (tag === 'CODE' && /^language-[\w-]+$/.test(node.getAttribute('class') || '')) {
				el.className = node.getAttribute('class');
			}
			walk(node, el);
			dst.appendChild(el);
		});
	})(doc.body, out);

	return out;
}

// Our own showdown converter (tables etc. on) without touching the options Frappe's other
// Markdown fields use. `showdown` is bundled inside Frappe's desk JS and is NOT a global, so the
// Converter class is reached through Frappe's own instance (frappe.md2html, created by the first
// frappe.markdown() call).
let pc_converter = null;
function pc_get_converter() {
	if (pc_converter) return pc_converter;
	let Converter = typeof showdown !== 'undefined' ? showdown.Converter : null;
	if (!Converter && frappe.markdown) {
		frappe.markdown(''); // makes sure frappe.md2html exists
		Converter = frappe.md2html && frappe.md2html.constructor;
	}
	if (!Converter) return null;
	pc_converter = new Converter({
		tables: true,
		strikethrough: true,
		ghCodeBlocks: true,
		simplifiedAutoLink: true,
		simpleLineBreaks: true,
		literalMidWordUnderscores: true,
		headerLevelStart: 3,
		disableForced4SpacesIndentedSublists: true,
	});
	return pc_converter;
}

function pc_render_markdown(container, raw) {
	const converter = pc_get_converter();
	if (!converter) {
		// Markdown library unavailable: still show the text safely, keeping its line breaks.
		container.style.whiteSpace = 'pre-wrap';
		container.textContent = raw;
		return;
	}
	let text = raw;
	// While streaming, an unfinished ``` block would swallow the rest as plain text; close it so
	// code renders as code as soon as it starts.
	if (((text.match(/```/g) || []).length % 2) === 1) text += '\n```';

	container.style.whiteSpace = '';
	container.replaceChildren(pc_sanitize(converter.makeHtml(text)));
	container.querySelectorAll('table').forEach((table) => {
		const wrap = document.createElement('div');
		wrap.className = 'pc-table-wrap';
		table.parentNode.insertBefore(wrap, table);
		wrap.appendChild(table);
	});
}

// ---- Page ------------------------------------------------------------------------------------

const PC_ICON_SEND = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg>';
const PC_ICON_STOP = '<svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><rect x="5" y="5" width="14" height="14" rx="2"/></svg>';

// Suggested questions. `send: false` only fills the box (they need a value typed in first).
function pc_suggestions() {
	const has = (r) => frappe.user && frappe.user.has_role && frappe.user.has_role(r);
	const list = [
		{ text: 'How does the salary payment process work?', send: true },
		{ text: 'What happens after a commit is approved?', send: true },
		{ text: 'What is the status of project ', send: false },
	];
	if (has('System Manager') || has('staff, RnD')) {
		list.push({ text: 'Why is the salary missing for employee ', send: false, tail: ' in November?' });
	}
	if (has('System Manager')) {
		list.push({ text: 'How many Kafka consumer messages are there for each status?', send: true });
	}
	return list;
}

frappe.pages['pragati-chat'].on_page_load = function (wrapper) {
	const page = frappe.ui.make_app_page({
		parent: wrapper,
		title: 'Pragati',
		single_column: true,
	});
	$(wrapper).find('.page-head').hide(); // the chat has its own header

	const history = []; // [{role, content}] sent back for follow-up questions
	let streaming = false;
	let controller = null; // AbortController of the reply being streamed
	let stickToBottom = true; // follow new text only while the reader is at the bottom
	const NEAR_BOTTOM_PX = 60;

	page.body.html(`
		<div class="pragati-chat">
			<div class="pc-app">
				<div class="pc-header">
					<div class="pc-avatar">P</div>
					<div>
						<div class="pc-title">Pragati</div>
						<div class="pc-sub"><span class="pc-dot"></span>RnD Ops assistant</div>
					</div>
					<div class="pc-grow"></div>
					<button class="btn btn-default btn-sm pc-new">New chat</button>
				</div>
				<div class="pc-scroll-wrap">
					<div class="pc-scroll"><div class="pc-inner"></div></div>
					<button class="pc-jump btn btn-default btn-sm">&darr; Jump to latest</button>
				</div>
				<div class="pc-composer-wrap">
					<div class="pc-composer">
						<textarea class="pc-input" rows="1" placeholder="Message Pragati..."></textarea>
						<button class="pc-send" title="Send" disabled>${PC_ICON_SEND}</button>
					</div>
					<div class="pc-hint">Enter to send &middot; Shift+Enter for a new line &middot; Pragati can make mistakes, so check important details.</div>
				</div>
			</div>
		</div>
	`);

	const $root = $(page.body).find('.pragati-chat');
	const scrollEl = $root.find('.pc-scroll')[0];
	const $inner = $root.find('.pc-inner');
	const $input = $root.find('.pc-input');
	const inputEl = $input[0];
	const $send = $root.find('.pc-send');
	const $jump = $root.find('.pc-jump');

	// ---- scrolling ----
	const distanceFromBottom = () => scrollEl.scrollHeight - scrollEl.scrollTop - scrollEl.clientHeight;
	const scrollToBottom = () => { scrollEl.scrollTop = scrollEl.scrollHeight; };
	const updateJump = () => $jump.toggle(streaming && !stickToBottom);
	// Reading position decides whether we follow: scrolling up (even mid-stream) stops following,
	// scrolling back to the bottom resumes it.
	scrollEl.addEventListener('scroll', () => {
		stickToBottom = distanceFromBottom() < NEAR_BOTTOM_PX;
		updateJump();
	}, { passive: true });
	$jump.on('click', () => { stickToBottom = true; scrollToBottom(); updateJump(); });

	// ---- composer ----
	function autosize() {
		inputEl.style.height = 'auto';
		inputEl.style.height = Math.min(inputEl.scrollHeight, 160) + 'px';
	}
	function refreshSendState() {
		if (streaming) return;
		$send.prop('disabled', !($input.val() || '').trim());
	}
	function setBusy(busy) {
		streaming = busy;
		$send.toggleClass('stop', busy).prop('disabled', false).attr('title', busy ? 'Stop' : 'Send')
			.html(busy ? PC_ICON_STOP : PC_ICON_SEND);
		if (!busy) refreshSendState();
		updateJump();
	}
	$input.on('input', () => { autosize(); refreshSendState(); });

	// ---- messages ----
	function clearWelcome() { $inner.find('.pc-welcome').remove(); }

	function showWelcome() {
		const $w = $(`
			<div class="pc-welcome">
				<div class="pc-avatar">P</div>
				<h3>Hi, I'm Pragati</h3>
				<p>Ask about a project or application, how a process works, or why something is missing.</p>
				<div class="pc-chips"></div>
			</div>`);
		pc_suggestions().forEach((s) => {
			$('<button type="button" class="pc-chip">').text(s.text.trim() + (s.tail ? '...' : s.send ? '' : '...'))
				.on('click', () => {
					if (s.send) { $input.val(s.text); send(); return; }
					$input.val(s.text);
					autosize(); refreshSendState();
					inputEl.focus();
					inputEl.setSelectionRange(s.text.length, s.text.length);
					if (s.tail) { inputEl.dataset.tail = s.tail; inputEl.dataset.tailPrefix = s.text; } // appended on send
				}).appendTo($w.find('.pc-chips'));
		});
		$inner.append($w);
	}

	function addUserMessage(text) {
		const $row = $('<div class="pc-msg user">');
		$('<div class="pc-bubble-user">').text(text).appendTo($row); // plain text, never HTML
		$inner.append($row);
	}

	function addAssistantRow() {
		const $row = $('<div class="pc-msg assistant">');
		$('<div class="pc-avatar sm">P</div>').appendTo($row);
		const $body = $('<div class="pc-body">').appendTo($row);
		const $md = $('<div class="pc-md">').appendTo($body);
		$inner.append($row);
		return { $row, $body, md: $md[0] };
	}

	function setThinking(md) {
		md.innerHTML = '<span class="pc-dots"><span></span><span></span><span></span></span>';
	}

	function copyText(text) {
		frappe.utils.copy_to_clipboard(text);
	}

	// Per-code-block copy buttons, added once a reply is finished (not on every streamed repaint).
	function addCodeCopyButtons(md) {
		md.querySelectorAll('pre').forEach((pre) => {
			if (pre.querySelector('.pc-copy-code')) return;
			const btn = document.createElement('button');
			btn.type = 'button';
			btn.className = 'pc-copy-code';
			btn.textContent = 'Copy';
			btn.addEventListener('click', () => {
				copyText(pre.querySelector('code') ? pre.querySelector('code').textContent : pre.textContent);
				btn.textContent = 'Copied';
				setTimeout(() => { btn.textContent = 'Copy'; }, 1200);
			});
			pre.appendChild(btn);
		});
	}

	function addActions($body, getText) {
		const $a = $('<div class="pc-actions">').appendTo($body);
		$('<a role="button" tabindex="0">Copy</a>').on('click', function () {
			copyText(getText());
			const $t = $(this).text('Copied');
			setTimeout(() => $t.text('Copy'), 1200);
		}).appendTo($a);
	}

	// ---- sending / streaming ----
	async function send() {
		let message = ($input.val() || '').trim();
		if (!message || streaming) return;
		// A chip's fixed ending (e.g. " in November?") is added only if the chip's text is still there.
		if (inputEl.dataset.tail && message.startsWith((inputEl.dataset.tailPrefix || '').trim())) {
			message += inputEl.dataset.tail;
		}
		delete inputEl.dataset.tail;
		delete inputEl.dataset.tailPrefix;

		clearWelcome();
		addUserMessage(message);
		$input.val('');
		autosize();
		stickToBottom = true; // sending always brings you to the new reply
		const { $body, md } = addAssistantRow();
		setThinking(md);
		scrollToBottom();

		let raw = '';
		let frame = null;
		let failed = null;
		const paint = () => {
			frame = null;
			if (raw) pc_render_markdown(md, raw);
			if (stickToBottom) scrollToBottom();
		};
		const schedulePaint = () => { if (frame === null) frame = requestAnimationFrame(paint); };

		controller = new AbortController();
		setBusy(true);

		try {
			const resp = await fetch('/api/method/rndopsapp.chatbot_assistant.chat_stream', {
				method: 'POST',
				credentials: 'same-origin',
				headers: {
					'Content-Type': 'application/json',
					'Accept': 'application/x-ndjson',
					'X-Frappe-CSRF-Token': frappe.csrf_token,
				},
				body: JSON.stringify({ message: message, history: history }),
				signal: controller.signal,
			});
			if (!resp.ok || !resp.body) throw new Error(`Request failed (${resp.status})`);

			const reader = resp.body.getReader();
			const decoder = new TextDecoder();
			let buffer = '';
			for (;;) {
				const { value, done } = await reader.read();
				if (done) break;
				buffer += decoder.decode(value, { stream: true });
				let nl;
				while ((nl = buffer.indexOf('\n')) >= 0) {
					const line = buffer.slice(0, nl).trim();
					buffer = buffer.slice(nl + 1);
					if (!line) continue;
					let evt;
					try { evt = JSON.parse(line); } catch (e) { continue; }
					if (evt.t === 'token') { raw += evt.v; schedulePaint(); }
					else if (evt.t === 'error') { failed = evt.v; }
				}
			}
		} catch (err) {
			if (err.name !== 'AbortError') failed = err.message || 'Request failed';
		} finally {
			if (frame !== null) cancelAnimationFrame(frame);
			controller = null;
		}

		// final paint with whatever arrived (also covers a Stop mid-reply)
		if (raw) pc_render_markdown(md, raw);
		else md.textContent = '';
		if (failed) {
			$('<div class="pc-error">').text(failed).appendTo($body);
		} else if (!raw) {
			md.textContent = '(stopped)';
		}
		if (raw) {
			addCodeCopyButtons(md);
			addActions($body, () => raw);
			history.push({ role: 'user', content: message });
			history.push({ role: 'assistant', content: raw });
		}
		setBusy(false);
		if (stickToBottom) scrollToBottom();
		inputEl.focus();
	}

	$send.on('click', () => {
		if (streaming) { if (controller) controller.abort(); }
		else send();
	});
	$input.on('keydown', (e) => {
		if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) {
			e.preventDefault();
			send();
		} else if (e.key === 'Escape' && streaming && controller) {
			controller.abort();
		}
	});
	$root.find('.pc-new').on('click', () => {
		if (controller) controller.abort();
		history.length = 0;
		$inner.empty();
		$input.val('');
		autosize();
		refreshSendState();
		showWelcome();
		inputEl.focus();
	});

	showWelcome();
	inputEl.focus();
};
