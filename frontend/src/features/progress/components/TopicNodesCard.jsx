import { TopicDetail } from './TopicDetail'

const LAYOUT = [
  { x: 120, y: 150 },
  { x: 280, y: 80 },
  { x: 280, y: 220 },
  { x: 440, y: 60 },
  { x: 440, y: 150 },
  { x: 440, y: 240 },
  { x: 440, y: 300 },
]

function bandFill(band) {
  if (band === 'mastered') return '#2a9b6a'
  if (band === 'medium') return '#c9852a'
  return '#ef4444'
}

function decorativeEdges(count) {
  if (count < 2) return []
  const pairs = [
    [0, 1],
    [0, 2],
    [1, 3],
    [1, 4],
    [2, 5],
    [2, 6],
  ]
  return pairs.filter(([a, b]) => a < count && b < count)
}

export function TopicNodesCard({ nodes, selectedTopicId, onSelectTopic, onQuiz, onChat }) {
  const selected = nodes.find((node) => node.id === selectedTopicId) ?? null
  const placed = nodes.slice(0, LAYOUT.length).map((node, index) => ({
    ...node,
    ...LAYOUT[index],
  }))
  const edges = decorativeEdges(placed.length)
  return (
    <div className="prog-card" data-testid="prog-topic-nodes">
      <div className="prog-card-head">
        <div>
          <h3>Граф знаний</h3>
          <div className="prog-card-sub">Нажмите на тему — откроются действия</div>
        </div>
      </div>
      {placed.length === 0 ? (
        <p className="prog-empty">Пока нет тем по выбранным материалам.</p>
      ) : (
        <>
          <div className="kg-wrap" data-testid="prog-knowledge-graph">
            <svg viewBox="0 0 560 340" role="img" aria-label="Граф знаний">
              {edges.map(([from, to]) => (
                <line
                  key={`${from}-${to}`}
                  className="kg-edge"
                  data-testid="prog-graph-edge"
                  x1={placed[from].x}
                  y1={placed[from].y}
                  x2={placed[to].x}
                  y2={placed[to].y}
                />
              ))}
              {placed.map((node) => (
                <g key={node.id} transform={`translate(${node.x} ${node.y})`}>
                  <circle
                    r={22}
                    fill={bandFill(node.band)}
                    stroke="#0b1c1a"
                    strokeWidth="2"
                  />
                  <text className="kg-label" textAnchor="middle" y="40">
                    {node.name}
                  </text>
                </g>
              ))}
            </svg>
          </div>
          <ul className="prog-node-list">
            {nodes.map((node) => (
              <li key={node.id}>
                <button
                  type="button"
                  className={`prog-node-row${node.id === selectedTopicId ? ' is-selected' : ''}`}
                  data-testid={`prog-topic-${node.id}`}
                  onClick={() => onSelectTopic?.(node.id)}
                >
                  <span className={`prog-band-dot ${node.bandClass}`} aria-hidden="true" />
                  <span className="prog-node-name">{node.name}</span>
                  <span className="prog-node-mastery" data-testid={`prog-topic-mastery-${node.id}`}>
                    {node.masteryLabel}
                  </span>
                </button>
              </li>
            ))}
          </ul>
        </>
      )}
      <div className="kg-legend">
        <span>
          <i className="prog-band-mastered" aria-hidden="true" />
          Усвоено ≥70%
        </span>
        <span>
          <i className="prog-band-medium" aria-hidden="true" />
          Средне 40–69%
        </span>
        <span>
          <i className="prog-band-weak" aria-hidden="true" />
          Слабо &lt;40%
        </span>
      </div>
      <TopicDetail topic={selected} onQuiz={onQuiz} onChat={onChat} />
    </div>
  )
}
