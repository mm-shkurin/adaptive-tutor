import { bandFill } from '../logic/knowledgeGraphLayout'

export function KnowledgeGraphSvg({ placed, edges, selectedTopicId, onSelectTopic }) {
  return (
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
          <g
            key={node.id}
            transform={`translate(${node.x} ${node.y})`}
            role="button"
            tabIndex={0}
            data-testid={`prog-graph-node-${node.id}`}
            className={node.id === selectedTopicId ? 'kg-node is-selected' : 'kg-node'}
            onClick={() => onSelectTopic?.(node.id)}
            onKeyDown={(event) => {
              if (event.key === 'Enter' || event.key === ' ') {
                event.preventDefault()
                onSelectTopic?.(node.id)
              }
            }}
          >
            <circle r={22} fill={bandFill(node.band)} stroke="#0b1c1a" strokeWidth="2" />
            <text className="kg-label" textAnchor="middle" y="40">
              {node.name}
            </text>
          </g>
        ))}
      </svg>
    </div>
  )
}
