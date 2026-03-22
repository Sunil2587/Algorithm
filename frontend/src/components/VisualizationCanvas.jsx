import React, { useEffect, useRef } from 'react';

const getBarColor = (index, state) => {
  if (state?.sorted_indices?.includes(index)) return '#10b981'; // Emerald
  if (state?.swapped_indices?.includes(index)) return '#f59e0b'; // Amber
  if (state?.compared_indices?.includes(index)) return '#f43f5e'; // Rose
  return '#3b82f6'; // Blue
};

const normalizeArray = (arr, maxValue = 100) => {
  if (arr.length === 0) return [];
  const max = Math.max(...arr);
  return arr.map((val) => (val / max) * maxValue);
};

export const VisualizationCanvas = ({ state, type = 'sorting' }) => {
  const canvasRef = useRef(null);
  const containerRef = useRef(null);

  useEffect(() => {
    if (!canvasRef.current || !state) return;

    const canvas = canvasRef.current;
    const container = containerRef.current;

    // Set canvas size to match container
    if (container) {
      const rect = container.getBoundingClientRect();
      canvas.width = rect.width || 800;
      canvas.height = rect.height || 400;
    } else {
      canvas.width = 800;
      canvas.height = 400;
    }

    const ctx = canvas.getContext('2d');

    // Clear with dark gradient background
    const gradient = ctx.createLinearGradient(0, 0, 0, canvas.height);
    gradient.addColorStop(0, '#0a0b10');
    gradient.addColorStop(1, '#11131a');
    ctx.fillStyle = gradient;
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    if (type === 'sorting' && state.array) {
      drawSortingVisualization(ctx, state, canvas);
    }
  }, [state, type]);

  const drawSortingVisualization = (ctx, state, canvas) => {
    const arr = state.array;
    if (!arr || arr.length === 0) return;

    const normalized = normalizeArray(arr, canvas.height * 0.75);
    const barWidth = canvas.width / arr.length;
    const padding = 8;
    const barSpacing = Math.max(2, Math.floor(canvas.width / arr.length * 0.1));

    normalized.forEach((height, index) => {
      const x = index * barWidth + padding + (barSpacing / 2);
      const actualWidth = barWidth - padding - barSpacing;
      const y = canvas.height - height - padding;
      const color = getBarColor(index, state);

      // Draw shadow for depth
      ctx.fillStyle = 'rgba(0, 0, 0, 0.5)';
      ctx.fillRect(x, y + 3, actualWidth, height);

      // Draw bar with gradient
      const barGradient = ctx.createLinearGradient(x, y, x, y + height);
      barGradient.addColorStop(0, adjustBrightness(color, 1.2));
      barGradient.addColorStop(1, color);
      ctx.fillStyle = barGradient;
      ctx.fillRect(x, y, actualWidth, height);

      // Draw border with glow effect
      ctx.strokeStyle = color;
      ctx.lineWidth = 1;
      ctx.strokeRect(x, y, actualWidth, height);

      // Add glow effect for active bars
      if (
        state?.sorted_indices?.includes(index) ||
        state?.swapped_indices?.includes(index) ||
        state?.compared_indices?.includes(index)
      ) {
        ctx.shadowColor = color;
        ctx.shadowBlur = 15;
        ctx.strokeStyle = '#ffffff';
        ctx.lineWidth = 2;
        ctx.strokeRect(x, y, actualWidth, height);
        ctx.shadowBlur = 0;
      }

      // Draw value text
      ctx.fillStyle = '#ffffff';
      ctx.font = 'bold 12px monospace';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'top';
      if (height > 30 && actualWidth > 15) {
        ctx.fillText(arr[index], x + actualWidth / 2, y + 5);
      }
    });

    // Draw title and stats
    ctx.fillStyle = '#9ca3af'; // text-gray-400
    ctx.font = 'bold 14px sans-serif';
    ctx.textAlign = 'left';
    ctx.fillText(`Step: ${state.step || 0}`, 15, 20);
    ctx.fillStyle = '#e5e7eb'; // text-gray-200
    ctx.fillText(`Action: ${(state.action || 'Sorting').toUpperCase()}`, 15, 40);
  };

  const adjustBrightness = (color, factor) => {
    let num = parseInt(color.replace('#', ''), 16);
    let amt = Math.round(2.55 * (factor - 1));
    let R = (num >> 16) + amt;
    let G = (num >> 8 & 0x00FF) + amt;
    let B = (num & 0x0000FF) + amt;
    return (
      '#' +
      (0x1000000 + (R < 255 ? (R < 1 ? 0 : R) : 255) * 0x10000 +
        (G < 255 ? (G < 1 ? 0 : G) : 255) * 0x100 +
        (B < 255 ? (B < 1 ? 0 : B) : 255))
        .toString(16)
        .slice(1)
    );
  };

  return (
    <div ref={containerRef} className="w-full h-full">
      <canvas
        ref={canvasRef}
        className="w-full h-full"
        style={{
          boxShadow: 'inset 0 0 20px rgba(0, 0, 0, 0.5)',
          display: 'block'
        }}
      />
    </div>
  );
};
