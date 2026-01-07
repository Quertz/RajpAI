import React from 'react'

export default function StatCard({ stat }) {
  const Icon = stat.icon

  return (
    <div className="bg-slate-800 rounded-lg p-6 border border-slate-700">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm text-slate-400">{stat.name}</p>
          <p className="text-2xl font-bold text-white mt-2">{stat.value}</p>
          <p
            className={`text-sm mt-2 ${
              stat.changeType === 'positive' ? 'text-green-400' : 'text-red-400'
            }`}
          >
            {stat.change}
          </p>
        </div>
        <div className="w-12 h-12 bg-blue-500/20 rounded-lg flex items-center justify-center">
          <Icon className="text-blue-400" size={24} />
        </div>
      </div>
    </div>
  )
}
