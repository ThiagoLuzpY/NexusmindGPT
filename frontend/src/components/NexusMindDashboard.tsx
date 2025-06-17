// src/components/NexusMindDashboard.tsx

'use client'

import { useState } from 'react'
import { Card, CardContent } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Button } from '@/components/ui/button'
import { Sparkles, FileBarChart2 } from 'lucide-react'
import axios from 'axios'

export default function NexusMindDashboard() {
  const [question, setQuestion] = useState('')
  const [chat, setChat] = useState([
    {
      sender: 'ia',
      text: '📊 Relatório do cliente analisado. Deseja explorar mais sobre vendas por cidade, ticket médio por canal ou prever o desempenho do próximo mês?',
      options: ['Ranking por cidade', 'Ticket médio por canal', 'Projeção de Julho']
    }
  ])
  const [loading, setLoading] = useState(false)
  const [files, setFiles] = useState<File[]>([])

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files) {
      setFiles(Array.from(e.target.files))
    }
  }

  const handleAnalisarArquivos = async () => {
    if (files.length === 0) return
    setLoading(true)

    setChat(prev => [
      ...prev,
      { sender: 'ia', text: '📥 Arquivos enviados. Gerando overview inicial com IA...' }
    ])

    try {
      const formData = new FormData()
      files.forEach(file => formData.append('arquivos', file))

      const uploadResp = await axios.post('http://localhost:5050/upload', formData)
      const arquivosSalvos = uploadResp.data.arquivos_salvos

      const response = await axios.post('http://localhost:5050/executar', {
        arquivos: arquivosSalvos,
        cliente_id: 1,
        pergunta_usuario: ''
      })

      setChat(prev => [
        ...prev,
        { sender: 'ia', text: response.data.resposta }
      ])
    } catch (error) {
      setChat(prev => [
        ...prev,
        { sender: 'ia', text: '❌ Erro ao executar a análise.' }
      ])
    }

    setLoading(false)
  }

  const handlePerguntarIA = async () => {
    if (!question) return
    setLoading(true)

    setChat(prev => [
      ...prev,
      { sender: 'user', text: question },
      { sender: 'ia', text: '🧠 Consultando memória e contexto...' }
    ])

    try {
      const response = await axios.post('http://localhost:5050/perguntar', {
        cliente_id: 1,
        pergunta_usuario: question
      })

      setChat(prev => [
        ...prev.slice(0, -1),
        { sender: 'ia', text: response.data.resposta }
      ])
    } catch (error) {
      setChat(prev => [
        ...prev.slice(0, -1),
        { sender: 'ia', text: '❌ Erro de conexão com a IA.' }
      ])
    }

    setLoading(false)
    setQuestion('')
  }

  return (
    <div className="min-h-screen bg-black text-white p-8 space-y-6">
      <h1 className="text-3xl font-bold text-center tracking-tight text-cyan-400">NexusMind™ v1.0</h1>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card className="col-span-2 bg-gradient-to-br from-zinc-900 to-zinc-800 border border-cyan-500">
          <CardContent className="space-y-4">
            {chat.map((entry, index) => (
              <div key={index} className={`p-4 rounded-xl ${entry.sender === 'ia' ? 'bg-zinc-900 border-l-4 border-cyan-500' : 'bg-zinc-800 text-right'}`}>
                <p className="text-xl text-white whitespace-pre-line font-medium">{entry.text}</p>
                {entry.options && (
                  <div className="flex flex-wrap mt-2 gap-2">
                    {entry.options.map((opt, i) => (
                      <Button key={i} size="sm" variant="secondary" className="text-xs" onClick={() => setQuestion(opt)}>
                        {opt}
                      </Button>
                    ))}
                  </div>
                )}
              </div>
            ))}
          </CardContent>
        </Card>

        <Card className="bg-gradient-to-b from-zinc-800 to-zinc-900 border border-teal-500">
          <CardContent className="space-y-3">
            <div className="text-sm text-gray-300">Selecione os arquivos Excel (.xlsx):</div>
            <Input
              type="file"
              multiple
              accept=".xlsx"
              onChange={handleFileChange}
              className="bg-zinc-800 border border-cyan-600 text-white"
            />
            {files.length > 0 && (
              <div className="text-xs text-green-400">
                {files.map(f => f.name).join(', ')}
              </div>
            )}
            <div className="text-sm text-gray-300 mt-2">Digite uma pergunta:</div>
            <Input
              value={question}
              onChange={e => setQuestion(e.target.value)}
              placeholder="Ex: O que causou a queda no ticket médio de junho?"
              className="bg-zinc-800 border border-cyan-600 text-white"
            />
            <div className="flex flex-col space-y-2 pt-2">
              <Button
                onClick={handleAnalisarArquivos}
                disabled={loading}
                className="w-full bg-emerald-600 hover:bg-emerald-500"
              >
                <FileBarChart2 className="w-4 h-4 mr-2" /> {loading ? 'Analisando...' : 'Analisar Arquivos'}
              </Button>
              <Button
                onClick={handlePerguntarIA}
                disabled={loading}
                className="w-full bg-cyan-600 hover:bg-cyan-500"
              >
                <Sparkles className="w-4 h-4 mr-2" /> {loading ? 'Consultando IA...' : 'Perguntar à IA'}
              </Button>
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}