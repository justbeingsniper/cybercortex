import { useEffect, useRef } from 'react'
import * as d3 from 'd3'

function GraphView({ nodes, edges }) {
  const svgRef = useRef()

  useEffect(() => {
    if (!nodes || !edges || nodes.length === 0) return

    const width = 800
    const height = 600

    d3.select(svgRef.current).selectAll('*').remove()

    const svg = d3.select(svgRef.current)
      .attr('width', width)
      .attr('height', height)
      .attr('viewBox', [0, 0, width, height])

    const simulation = d3.forceSimulation(nodes)
      .force('link', d3.forceLink(edges).id(d => d.host_id || d.event_id).distance(100))
      .force('charge', d3.forceManyBody().strength(-300))
      .force('center', d3.forceCenter(width / 2, height / 2))

    const link = svg.append('g')
      .selectAll('line')
      .data(edges)
      .join('line')
      .attr('stroke', '#00d9ff')
      .attr('stroke-opacity', 0.6)
      .attr('stroke-width', 2)

    const node = svg.append('g')
      .selectAll('circle')
      .data(nodes)
      .join('circle')
      .attr('r', d => d.label === 'Host' ? 12 : 8)
      .attr('fill', d => d.label === 'Host' ? '#06ffa5' : '#ff006e')
      .call(drag(simulation))

    const label = svg.append('g')
      .selectAll('text')
      .data(nodes)
      .join('text')
      .text(d => d.hostname || d.event_id || d.host_id)
      .attr('font-size', 10)
      .attr('fill', '#ffffff')
      .attr('dx', 15)
      .attr('dy', 4)

    simulation.on('tick', () => {
      link
        .attr('x1', d => {
          const source = nodes.find(n => (n.host_id || n.event_id) === d.source)
          return source ? source.x : 0
        })
        .attr('y1', d => {
          const source = nodes.find(n => (n.host_id || n.event_id) === d.source)
          return source ? source.y : 0
        })
        .attr('x2', d => {
          const target = nodes.find(n => (n.host_id || n.event_id) === d.target)
          return target ? target.x : 0
        })
        .attr('y2', d => {
          const target = nodes.find(n => (n.host_id || n.event_id) === d.target)
          return target ? target.y : 0
        })

      node
        .attr('cx', d => d.x)
        .attr('cy', d => d.y)

      label
        .attr('x', d => d.x)
        .attr('y', d => d.y)
    })

    function drag(simulation) {
      function dragstarted(event) {
        if (!event.active) simulation.alphaTarget(0.3).restart()
        event.subject.fx = event.subject.x
        event.subject.fy = event.subject.y
      }

      function dragged(event) {
        event.subject.fx = event.x
        event.subject.fy = event.y
      }

      function dragended(event) {
        if (!event.active) simulation.alphaTarget(0)
        event.subject.fx = null
        event.subject.fy = null
      }

      return d3.drag()
        .on('start', dragstarted)
        .on('drag', dragged)
        .on('end', dragended)
    }

    return () => {
      simulation.stop()
    }
  }, [nodes, edges])

  return (
    <div className="bg-cyber-dark rounded-lg p-4 border border-cyber-blue/30">
      <svg ref={svgRef}></svg>
    </div>
  )
}

export default GraphView
