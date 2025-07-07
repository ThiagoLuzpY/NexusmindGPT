'use client'

import { useState, useEffect } from 'react'
import { Card, CardContent } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Button } from '@/components/ui/button'
import { Sparkles, FileBarChart2 } from 'lucide-react'
import axios from 'axios'
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  LineChart,
  Line,
} from 'recharts'

export default function NexusMindDashboard() {
  const [question, setQuestion] = useState('')
  const [chat, setChat] = useState([
    {
      sender: 'ia',
      text: '📊 Relatório do cliente analisado. Deseja explorar mais sobre vendas por cidade, ticket médio por canal ou prever o desempenho do próximo mês?',
      options: ['📍 Ranking por Cidade', '📊 Ticket Médio por Canal', '📈 Projeção do Mês Atual']
    }
  ])
  const [loading, setLoading] = useState(false)
  const [files, setFiles] = useState<File[]>([])
  const [graficos, setGraficos] = useState<any>(null)
  const [visao, setVisao] = useState<string>('')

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
      { sender: 'ia', text: 'Arquivos enviados. Gerando overview inicial com IA...', options: [] }
    ])

    try {
      const formData = new FormData()
      files.forEach(file => formData.append('arquivos', file))

      const uploadResp = await axios.post('http://localhost:5050/upload', formData)
      const arquivosSalvos = uploadResp.data.arquivos_salvos

      const response = await axios.post('http://localhost:5050/executar', {
        arquivos: arquivosSalvos,
        id_cliente: 1,
        pergunta_usuario: ''
      })

      const graficosResp = await axios.get('http://localhost:5050/graficos?id_cliente=1')
      setGraficos(graficosResp.data)

      setChat(prev => [
        ...prev,
        { sender: 'ia', text: response.data.resposta, options: [] }
      ])
    } catch (error) {
      setChat(prev => [
        ...prev,
        { sender: 'ia', text: '❌ Erro ao executar a análise.', options: [] }
      ])
    }

    setLoading(false)
  }

  const handlePerguntarIA = async () => {
    if (!question) return
    setLoading(true)

    setChat(prev => [
      ...prev,
      { sender: 'user', text: question, options: [] },
      { sender: 'ia', text: '🧐 Consultando memória e contexto...', options: [] }
    ])

    try {
      const response = await axios.post('http://localhost:5050/perguntar', {
        id_cliente: 1,
        pergunta_usuario: question
      })

      setChat(prev => [
        ...prev.slice(0, -1),
        { sender: 'ia', text: response.data.resposta, options: [] }
      ])
    } catch (error) {
      setChat(prev => [
        ...prev.slice(0, -1),
        { sender: 'ia', text: '❌ Erro de conexão com a IA.', options: [] }
      ])
    }

    setLoading(false)
    setQuestion('')
  }

  return (
    <div className="min-h-screen bg-[#0b1120] text-white p-4">
      <h1 className="text-4xl font-bold text-center text-cyan-400 mb-4">NexusMind™ v1.0</h1>

      <div className="flex flex-col md:flex-row items-center justify-center gap-4 bg-[#1f2937] border border-cyan-800 p-4 rounded-xl mb-4">
        <Input
          type="file"
          multiple
          accept=".xlsx"
          onChange={handleFileChange}
          className="bg-zinc-800 border border-cyan-600 text-white max-w-sm"
        />
        <Button
          onClick={handleAnalisarArquivos}
          disabled={loading}
          className="bg-emerald-600 hover:bg-emerald-500"
        >
          <FileBarChart2 className="w-4 h-4 mr-2" /> {loading ? 'Analisando...' : 'Analisar Arquivos'}
        </Button>
      </div>

      <div className="grid grid-cols-12 gap-4">
        <div className="col-span-2 bg-[#1f2937] p-4 rounded-xl border border-cyan-700 min-h-[80vh]">
          <div className="font-semibold text-cyan-300 mb-4">Menu</div>
          {chat[0].options?.map((opt, i) => (
            <Button
              key={i}
              variant="secondary"
              className="w-full mb-2 text-sm"
              disabled={!graficos}
              onClick={() => setVisao(opt)}
            >
              {opt}
            </Button>
          ))}
        </div>

        <div className="col-span-6 space-y-4 max-h-[75vh] overflow-y-auto pr-2">
          {chat.map((entry, index) => (
            <div
              key={index}
              className={`p-4 rounded-xl shadow-xl whitespace-pre-line leading-relaxed border ${
                entry.sender === 'ia'
                  ? 'bg-[#1f2937] border-cyan-600 text-white'
                  : 'bg-[#334155] border-purple-500 text-sm italic text-gray-200'
              }`}
            >
              <p>{entry.text}</p>
            </div>
          ))}
        </div>

        <div className="col-span-4 space-y-6">
          <Card className="bg-[#1f2937] border border-cyan-700">
            <CardContent>
              <div className="font-semibold mb-2 text-white">Ranking de Produtos</div>
              <ResponsiveContainer width="100%" height={200}>
                <BarChart data={graficos?.grafico_barra || []}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="name" stroke="#ccc" />
                  <YAxis stroke="#ccc" />
                  <Tooltip />
                  <Bar dataKey="vendas" fill="#06b6d4" />
                </BarChart>
              </ResponsiveContainer>
            </CardContent>
          </Card>

          <Card className="bg-[#1f2937] border border-cyan-700">
            <CardContent>
              <div className="font-semibold mb-2 text-white">Previsão de Vendas</div>
              <ResponsiveContainer width="100%" height={200}>
                <LineChart data={graficos?.grafico_linha || []}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="mes" stroke="#ccc" />
                  <YAxis stroke="#ccc" />
                  <Tooltip />
                  <Line type="monotone" dataKey="vendas" stroke="#f472b6" strokeWidth={2} />
                </LineChart>
              </ResponsiveContainer>
            </CardContent>
          </Card>

          {visao === '📍 Ranking por Cidade' && (
            <Card className="bg-[#1f2937] border border-cyan-700">
              <CardContent>
                <div className="font-semibold text-white">📍 Ranking por Cidade</div>
                <ul className="mt-2 space-y-1 text-sm text-gray-200">
                  {graficos?.rankingCidade?.map((item: any, idx: number) => (
                    <li key={idx}>{idx + 1}. {item.cidade} - {item.vendas} vendas</li>
                  ))}
                </ul>
              </CardContent>
            </Card>
          )}

          {visao === '📊 Ticket Médio por Canal' && (
            <Card className="bg-[#1f2937] border border-cyan-700">
              <CardContent>
                <div className="font-semibold text-white">📊 Ticket Médio por Canal</div>
                <ul className="mt-2 space-y-1 text-sm text-gray-200">
                  {graficos?.ticketCanal?.map((item: any, idx: number) => (
                    <li key={idx}>{item.canal}: R$ {item.ticketMedio.toFixed(2)}</li>
                  ))}
                </ul>
              </CardContent>
            </Card>
          )}

          {visao === '📈 Projeção do Mês Atual' && (
            <Card className="bg-[#1f2937] border border-cyan-700">
              <CardContent>
                <div className="font-semibold text-white">📈 Projeção do Mês Atual</div>
                <p className="mt-2 text-sm text-gray-200">{graficos?.projecaoAtual || 'Dados indisponíveis para projeção.'}</p>
              </CardContent>
            </Card>
          )}
        </div>
      </div>

      <div className="mt-6 bg-[#1f2937] p-6 rounded-xl border border-cyan-800">
        <div className="grid md:grid-cols-12 gap-4 items-end">
          <div className="md:col-span-10">
            <Input
              value={question}
              onChange={e => setQuestion(e.target.value)}
              placeholder="Ex: O que causou a queda no ticket médio de junho?"
              className="bg-zinc-800 border border-cyan-600 text-white w-full"
            />
          </div>
          <div className="md:col-span-2">
            <Button
              onClick={handlePerguntarIA}
              disabled={loading}
              className="w-full bg-cyan-600 hover:bg-cyan-500"
            >
              <Sparkles className="w-4 h-4 mr-2" /> {loading ? 'Consultando...' : 'Perguntar à IA'}
            </Button>
          </div>
        </div>
      </div>
    </div>
  )
}
