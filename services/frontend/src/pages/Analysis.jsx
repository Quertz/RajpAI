import React, { useState } from 'react'
import { useMutation, useQuery } from '@tanstack/react-query'
import { FiZap, FiCheck, FiX, FiAlertTriangle } from 'react-icons/fi'
import { api } from '../lib/api'
import { useStore } from '../store/useStore'
import LoadingSpinner from '../components/LoadingSpinner'
import toast from 'react-hot-toast'

export default function Analysis() {
  const { accountId, aiProvider, setAiProvider } = useStore()
  const [suggestions, setSuggestions] = useState(null)
  const [dryRun, setDryRun] = useState(true)
  const [selectedSuggestions, setSelectedSuggestions] = useState(new Set())

  // Načtení dostupných AI providerů
  const { data: providersData } = useQuery({
    queryKey: ['providers'],
    queryFn: api.getProviders,
  })

  // Mutation pro spuštění analýzy
  const analysisMutation = useMutation({
    mutationFn: () =>
      api.fullAnalysis({
        account_id: accountId,
        provider: aiProvider,
        optimization_goals: {
          target_roas: 4.0,
          max_cpc: 50,
          min_conversion_rate: 2.0,
        },
      }),
    onSuccess: (data) => {
      setSuggestions(data.analysis)
      toast.success('Analýza dokončena')
    },
    onError: (error) => {
      toast.error('Chyba při analýze: ' + error.message)
    },
  })

  // Mutation pro aplikaci změn
  const applyMutation = useMutation({
    mutationFn: (suggestions) =>
      api.applySuggestions({
        suggestions: suggestions,
        dry_run: dryRun,
      }),
    onSuccess: (data) => {
      if (dryRun) {
        toast.success('Dry Run dokončen - žádné změny nebyly provedeny')
      } else {
        toast.success(`Aplikováno ${data.applied_count} změn`)
      }
    },
    onError: (error) => {
      toast.error('Chyba při aplikaci: ' + error.message)
    },
  })

  const handleStartAnalysis = () => {
    if (!accountId) {
      toast.error('Nejprve nastavte Meta účet')
      return
    }
    analysisMutation.mutate()
  }

  const handleApplySuggestions = () => {
    const selected = suggestions?.suggestions?.filter((s, i) =>
      selectedSuggestions.has(i)
    )
    if (selected && selected.length > 0) {
      applyMutation.mutate(selected)
    } else {
      toast.error('Vyberte alespoň jeden návrh')
    }
  }

  const toggleSuggestion = (index) => {
    const newSet = new Set(selectedSuggestions)
    if (newSet.has(index)) {
      newSet.delete(index)
    } else {
      newSet.add(index)
    }
    setSelectedSuggestions(newSet)
  }

  const getPriorityColor = (priority) => {
    switch (priority) {
      case 'high':
        return 'bg-red-500/20 text-red-400'
      case 'medium':
        return 'bg-yellow-500/20 text-yellow-400'
      case 'low':
        return 'bg-blue-500/20 text-blue-400'
      default:
        return 'bg-slate-500/20 text-slate-400'
    }
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-white">AI Analýza</h1>
        <p className="mt-2 text-slate-400">
          Nechte AI analyzovat vaše kampaně a navrhnout optimalizace
        </p>
      </div>

      {/* AI Provider Selection */}
      <div className="bg-slate-800 rounded-lg p-6 border border-slate-700">
        <h2 className="text-lg font-semibold mb-4">AI Provider</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          {['openai', 'gemini', 'claude'].map((provider) => {
            const isAvailable = providersData?.providers?.[provider]?.available
            const isSelected = aiProvider === provider
            return (
              <button
                key={provider}
                onClick={() => setAiProvider(provider)}
                disabled={!isAvailable}
                className={`p-4 rounded-lg border-2 transition-all ${
                  isSelected
                    ? 'border-blue-500 bg-blue-500/10'
                    : 'border-slate-700 hover:border-slate-600'
                } ${!isAvailable && 'opacity-50 cursor-not-allowed'}`}
              >
                <div className="flex items-center justify-between">
                  <span className="font-medium capitalize">{provider}</span>
                  {isAvailable ? (
                    <FiCheck className="text-green-400" />
                  ) : (
                    <FiX className="text-red-400" />
                  )}
                </div>
                {providersData?.providers?.[provider]?.model && (
                  <div className="text-xs text-slate-400 mt-1">
                    {providersData.providers[provider].model}
                  </div>
                )}
              </button>
            )
          })}
        </div>
      </div>

      {/* Start Analysis */}
      <div className="bg-slate-800 rounded-lg p-6 border border-slate-700">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-lg font-semibold">Spustit analýzu</h2>
            <p className="text-sm text-slate-400 mt-1">
              Analyzuje všechny aktivní kampaně a navrhne optimalizace
            </p>
          </div>
          <button
            onClick={handleStartAnalysis}
            disabled={analysisMutation.isPending || !accountId}
            className="flex items-center space-x-2 px-6 py-3 bg-blue-600 hover:bg-blue-700 rounded-lg font-medium transition-colors disabled:opacity-50"
          >
            <FiZap />
            <span>
              {analysisMutation.isPending ? 'Analyzuji...' : 'Spustit analýzu'}
            </span>
          </button>
        </div>
      </div>

      {/* Loading State */}
      {analysisMutation.isPending && (
        <div className="bg-slate-800 rounded-lg p-12 border border-slate-700 text-center">
          <LoadingSpinner />
          <p className="text-slate-400 mt-4">
            AI analyzuje vaše kampaně, prosím vyčkejte...
          </p>
        </div>
      )}

      {/* Suggestions */}
      {suggestions && suggestions.suggestions && (
        <>
          {/* Summary */}
          <div className="bg-slate-800 rounded-lg p-6 border border-slate-700">
            <h2 className="text-lg font-semibold mb-2">Shrnutí</h2>
            <p className="text-slate-300">{suggestions.summary}</p>
          </div>

          {/* Suggestions List */}
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <h2 className="text-lg font-semibold">
                Návrhy optimalizací ({suggestions.suggestions.length})
              </h2>
              <label className="flex items-center space-x-2 text-sm">
                <input
                  type="checkbox"
                  checked={dryRun}
                  onChange={(e) => setDryRun(e.target.checked)}
                  className="w-4 h-4 rounded border-slate-600 bg-slate-700"
                />
                <span>Dry Run (bez skutečných změn)</span>
              </label>
            </div>

            {suggestions.suggestions.map((suggestion, index) => (
              <div
                key={index}
                className="bg-slate-800 rounded-lg p-6 border border-slate-700"
              >
                <div className="flex items-start justify-between">
                  <div className="flex items-start space-x-4 flex-1">
                    <input
                      type="checkbox"
                      checked={selectedSuggestions.has(index)}
                      onChange={() => toggleSuggestion(index)}
                      className="w-5 h-5 mt-1 rounded border-slate-600 bg-slate-700"
                    />
                    <div className="flex-1">
                      <div className="flex items-center space-x-3 mb-2">
                        <span
                          className={`px-2 py-1 text-xs rounded-full ${getPriorityColor(
                            suggestion.priority
                          )}`}
                        >
                          {suggestion.priority}
                        </span>
                        <span className="text-xs text-slate-400">
                          {suggestion.type}
                        </span>
                      </div>
                      <h3 className="font-medium text-white mb-2">
                        {suggestion.issue}
                      </h3>
                      <p className="text-slate-300 mb-3">
                        {suggestion.recommendation}
                      </p>
                      {suggestion.expected_impact && (
                        <div className="flex items-center space-x-2 text-sm text-green-400">
                          <FiAlertTriangle size={16} />
                          <span>{suggestion.expected_impact}</span>
                        </div>
                      )}
                      {suggestion.action && (
                        <div className="mt-4 p-3 bg-slate-900 rounded text-sm">
                          <div className="font-mono text-slate-400">
                            {suggestion.action.field}: {suggestion.action.current_value} →{' '}
                            {suggestion.action.proposed_value}
                          </div>
                        </div>
                      )}
                    </div>
                  </div>
                </div>
              </div>
            ))}
          </div>

          {/* Apply Button */}
          <div className="flex justify-end">
            <button
              onClick={handleApplySuggestions}
              disabled={
                selectedSuggestions.size === 0 || applyMutation.isPending
              }
              className="px-8 py-3 bg-green-600 hover:bg-green-700 rounded-lg font-medium transition-colors disabled:opacity-50"
            >
              {applyMutation.isPending
                ? 'Aplikuji...'
                : `Aplikovat vybrané (${selectedSuggestions.size})`}
            </button>
          </div>
        </>
      )}
    </div>
  )
}
