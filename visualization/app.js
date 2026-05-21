const statusEl = document.getElementById("status");
const statsEl = document.getElementById("stats");
const detailsBodyEl = document.getElementById("detailsBody");

const searchInput = document.getElementById("searchInput");
const topToolsInput = document.getElementById("topToolsInput");
const hopSelect = document.getElementById("hopSelect");
const layoutSelect = document.getElementById("layoutSelect");
const applyBtn = document.getElementById("applyBtn");
const resetBtn = document.getElementById("resetBtn");
const execBtn = document.getElementById("execBtn");
const explorerBtn = document.getElementById("explorerBtn");

const GRAPH_PATH = "../data/exports/cytoscape_graph.json";
const POS_CACHE_KEY = "threatwiki_graph_positions_v1";
let cy;
let fullNodes = [];
let fullEdges = [];
let viewMode = "explorer";

function setStatus(msg) {
  statusEl.textContent = msg;
}

function byId(arr) {
  const m = new Map();
  arr.forEach((x) => m.set(x.data.id, x));
  return m;
}

function buildStats(nodes, edges) {
  const actors = nodes.filter((n) => n.data.type === "threat_actor");
  const tools = nodes.filter((n) => n.data.type === "tool");
  const uses = edges.filter((e) => e.data.type === "USES");

  const actorSetByTool = new Map();
  uses.forEach((e) => {
    const toolId = e.data.target;
    const actorId = e.data.source;
    if (!actorSetByTool.has(toolId)) actorSetByTool.set(toolId, new Set());
    actorSetByTool.get(toolId).add(actorId);
  });

  const top = [...actorSetByTool.entries()]
    .map(([tool, set]) => ({ tool, count: set.size }))
    .sort((a, b) => b.count - a.count)[0];

  statsEl.innerHTML = "";
  const items = [
    ["Threat Actors", actors.length],
    ["Tools", tools.length],
    ["USES Edges", uses.length],
    ["Top Shared Tool Links", top ? top.count : 0],
  ];
  items.forEach(([k, v]) => {
    const div = document.createElement("div");
    div.className = "stat";
    div.innerHTML = `<div class="k">${k}</div><div class="v">${v}</div>`;
    statsEl.appendChild(div);
  });
}

function makeLayout(name) {
  if (name === "grid") return { name: "grid", fit: true, padding: 30 };
  if (name === "concentric") return { name: "concentric", fit: true, padding: 20, minNodeSpacing: 20 };
  return {
    name: "cose",
    fit: true,
    padding: 20,
    animate: false,
    idealEdgeLength: 120,
    nodeRepulsion: 7000,
  };
}

function getCachedPositions() {
  try {
    const raw = localStorage.getItem(POS_CACHE_KEY);
    return raw ? JSON.parse(raw) : null;
  } catch {
    return null;
  }
}

function savePositions() {
  if (!cy) return;
  const positions = {};
  cy.nodes().forEach((n) => {
    positions[n.id()] = n.position();
  });
  try {
    localStorage.setItem(POS_CACHE_KEY, JSON.stringify(positions));
  } catch {
    // ignore storage errors
  }
}

function renderGraph(nodes, edges) {
  const degree = new Map();
  edges.forEach((e) => {
    degree.set(e.data.source, (degree.get(e.data.source) || 0) + 1);
    degree.set(e.data.target, (degree.get(e.data.target) || 0) + 1);
  });

  const enhancedNodes = nodes.map((n) => {
    const d = degree.get(n.data.id) || 0;
    const showLabel = viewMode === "executive" ? d >= 6 || n.data.type === "threat_actor" : true;
    return {
      data: {
        ...n.data,
        degree: d,
        displayLabel: showLabel ? n.data.label : "",
      },
    };
  });

  if (cy) cy.destroy();

  cy = cytoscape({
    container: document.getElementById("cy"),
    elements: [...enhancedNodes, ...edges],
    layout: { name: "preset" },
    style: [
      {
        selector: "node",
        style: {
          label: "data(displayLabel)",
          "min-zoomed-font-size": 8,
          color: "#f2f6fa",
          "font-size": 9,
          "text-wrap": "wrap",
          "text-max-width": 80,
          "text-valign": "center",
          "text-halign": "center",
          width: "mapData(degree, 0, 70, 14, 48)",
          height: "mapData(degree, 0, 70, 14, 48)",
          "background-color": "#607d8b",
          "border-color": "#cfd8dc",
          "border-width": 1,
          "text-outline-color": "#0f1720",
          "text-outline-width": 2,
        },
      },
      {
        selector: 'node[type = "threat_actor"]',
        style: {
          "font-size": 11,
          "background-color": "#b46ce1",
          "border-color": "#e3b6ff",
          "border-width": 2,
        },
      },
      {
        selector: 'node[type = "tool"]',
        style: {
          "background-color": "#ff8b4a",
          "border-color": "#ffc09c",
        },
      },
      {
        selector: "edge",
        style: {
          width: "mapData(weight, 1, 5, 0.8, 2.5)",
          "line-color": "#8ea4bf",
          "target-arrow-color": "#8ea4bf",
          "target-arrow-shape": "triangle",
          "curve-style": "bezier",
          opacity: viewMode === "executive" ? 0.35 : 0.65,
        },
      },
      {
        selector: ".dim",
        style: { opacity: 0.12 },
      },
      {
        selector: ".focus",
        style: { opacity: 1, "border-width": 3, "line-color": "#ffffff", "target-arrow-color": "#ffffff" },
      },
    ],
  });

  const cached = getCachedPositions();
  if (cached) {
    let restored = 0;
    cy.nodes().forEach((n) => {
      const p = cached[n.id()];
      if (p && Number.isFinite(p.x) && Number.isFinite(p.y)) {
        n.position(p);
        restored += 1;
      }
    });
    if (restored > 0) {
      cy.fit(undefined, 30);
    } else {
      cy.layout(makeLayout(layoutSelect.value)).run();
    }
  } else {
    cy.layout(makeLayout(layoutSelect.value)).run();
  }

  cy.on("layoutstop", () => savePositions());
  cy.on("dragfree", "node", () => savePositions());

  cy.on("tap", "node", (evt) => {
    const node = evt.target;
    const neighborhood = node.closedNeighborhood();

    cy.elements().addClass("dim").removeClass("focus");
    neighborhood.removeClass("dim").addClass("focus");

    const deg = node.connectedEdges().length;
    const nbr = node.neighborhood("node").map((n) => n.data("label"));
    detailsBodyEl.innerHTML = `
      <strong>${node.data("label")}</strong><br/>
      Type: <code>${node.data("type")}</code><br/>
      Connections: <strong>${deg}</strong><br/><br/>
      <strong>Neighbor Nodes</strong><br/>
      ${nbr.slice(0, 50).map((x) => `- ${x}`).join("<br/>") || "None"}
    `;
  });

  cy.on("tap", (evt) => {
    if (evt.target === cy) {
      cy.elements().removeClass("dim focus");
      detailsBodyEl.textContent = "Click a node to inspect connections.";
    }
  });
}

function applyFilters() {
  const query = searchInput.value.trim().toLowerCase();
  const topN = Math.max(0, Number(topToolsInput.value || 0));
  const hops = Math.max(1, Number(hopSelect.value || 2));

  const actorNodes = fullNodes.filter((n) => n.data.type === "threat_actor");
  const toolNodes = fullNodes.filter((n) => n.data.type === "tool");
  const usesEdges = fullEdges.filter((e) => e.data.type === "USES");

  const actorCountByTool = new Map();
  usesEdges.forEach((e) => {
    const t = e.data.target;
    const a = e.data.source;
    if (!actorCountByTool.has(t)) actorCountByTool.set(t, new Set());
    actorCountByTool.get(t).add(a);
  });

  let allowedToolIds = new Set(toolNodes.map((n) => n.data.id));
  if (topN > 0) {
    const top = [...actorCountByTool.entries()]
      .map(([toolId, actorSet]) => ({ toolId, c: actorSet.size }))
      .sort((x, y) => y.c - x.c)
      .slice(0, topN)
      .map((x) => x.toolId);
    allowedToolIds = new Set(top);
  }

  let nodes = [...actorNodes, ...toolNodes.filter((n) => allowedToolIds.has(n.data.id))];
  let nodeMap = byId(nodes);
  let edges = usesEdges.filter((e) => nodeMap.has(e.data.source) && nodeMap.has(e.data.target));
  edges = edges.map((e) => ({ data: { ...e.data, weight: 1 } }));

  // optional text search (actor/tool names)
  if (query) {
    const keepNodeIds = new Set();
    nodes.forEach((n) => {
      const label = String(n.data.label || "").toLowerCase();
      if (label.includes(query)) keepNodeIds.add(n.data.id);
    });

    // Expand neighborhood by N hops to show interconnections:
    // tool -> actors -> tools (2 hops), etc.
    let frontier = new Set(keepNodeIds);
    for (let i = 0; i < hops; i += 1) {
      const next = new Set();
      edges.forEach((e) => {
        if (frontier.has(e.data.source) || frontier.has(e.data.target)) {
          if (!keepNodeIds.has(e.data.source)) next.add(e.data.source);
          if (!keepNodeIds.has(e.data.target)) next.add(e.data.target);
        }
      });
      next.forEach((id) => keepNodeIds.add(id));
      frontier = next;
      if (frontier.size === 0) break;
    }

    // Keep direct edges between selected subgraph nodes
    nodes = nodes.filter((n) => keepNodeIds.has(n.data.id));
    nodeMap = byId(nodes);
    edges = edges.filter((e) => {
      if (nodeMap.has(e.data.source) && nodeMap.has(e.data.target)) {
        return true;
      }
      return false;
    });
  }

  buildStats(nodes, edges);
  renderGraph(nodes, edges);
  setStatus(`Rendered ${nodes.length} nodes / ${edges.length} edges`);
}

function normalizeGraph(raw) {
  const rawNodes = raw?.elements?.nodes || [];
  const rawEdges = raw?.elements?.edges || [];

  const nodes = rawNodes
    .filter((n) => n?.data?.id)
    .map((n) => ({
      data: {
        id: n.data.id,
        label: n.data.label || n.data.id,
        type: n.data.type || "unknown",
      },
    }));

  const edges = rawEdges
    .filter((e) => e?.data?.source && e?.data?.target)
    .map((e) => ({
      data: {
        id: e.data.id || `${e.data.source}-${e.data.type || 'EDGE'}-${e.data.target}`,
        source: e.data.source,
        target: e.data.target,
        type: e.data.type || "EDGE",
      },
    }));

  return { nodes, edges };
}

async function init() {
  try {
    const resp = await fetch(GRAPH_PATH);
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    const raw = await resp.json();
    const norm = normalizeGraph(raw);

    fullNodes = norm.nodes;
    fullEdges = norm.edges;

    applyFilters();
  } catch (err) {
    setStatus("Failed to load graph JSON");
    detailsBodyEl.innerHTML = `Unable to load <code>${GRAPH_PATH}</code>.<br/>Run:<br/><code>python -m core.pipeline export-graph</code><br/>and serve project with:<br/><code>python -m http.server 8080</code>`;
    console.error(err);
  }
}

applyBtn.addEventListener("click", applyFilters);
resetBtn.addEventListener("click", () => {
  searchInput.value = "";
  topToolsInput.value = "300";
  hopSelect.value = "2";
  layoutSelect.value = "grid";
  viewMode = "explorer";
  applyFilters();
});

execBtn.addEventListener("click", () => {
  viewMode = "executive";
  searchInput.value = "";
  topToolsInput.value = "120";
  hopSelect.value = "2";
  layoutSelect.value = "cose";
  applyFilters();
});

explorerBtn.addEventListener("click", () => {
  viewMode = "explorer";
  topToolsInput.value = "300";
  layoutSelect.value = "grid";
  applyFilters();
});

// Fast defaults for large graphs: all actors + top shared tools.
topToolsInput.value = "300";
layoutSelect.value = "grid";
init();
