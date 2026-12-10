import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { fetchProgress } from '../../shared/api/backend/progressApi'
import { isSessionExpired } from '../../shared/session/authorizedRequest'
import { endSession } from '../../shared/session/authSession'
import { progressLoadResolved, progressLoadStarted } from './logic/progressLoadState'
import { progressView } from './logic/progressView'
import { chatForMaterialTarget, quizCreateTarget } from './logic/topicActions'

export function useProgressScreen() {
  const navigate = useNavigate()
  const [attempt, setAttempt] = useState(0)
  const [status, setStatus] = useState('loading')
  const [materialId, setMaterialId] = useState(null)
  const [selectedTopicId, setSelectedTopicId] = useState(null)
  const [panel, setPanel] = useState(null)

  useEffect(() => {
    const controller = new AbortController()
    setStatus(progressLoadStarted())
    fetchProgress(materialId, controller.signal)
      .then((body) => {
        const next = progressLoadResolved({
          aborted: controller.signal.aborted,
          expired: false,
          failed: false,
        })
        if (next == null) return
        setPanel(progressView(body, materialId))
        setStatus(next)
      })
      .catch((error) => {
        const expired = isSessionExpired(error)
        const next = progressLoadResolved({
          aborted: controller.signal.aborted,
          expired,
          failed: true,
        })
        if (next == null) return
        if (next === 'expired') {
          leaveIfExpired(error, navigate)
          return
        }
        setStatus(next)
      })
    return () => controller.abort()
  }, [attempt, materialId, navigate])

  function pickMaterial(id) {
    setMaterialId(id)
    setSelectedTopicId(null)
  }

  function selectTopic(id) {
    setSelectedTopicId(id)
  }

  function startTopicQuiz(topic) {
    const target = quizCreateTarget(topic)
    if (target) navigate(target.path, { state: target.state })
  }

  function askTopicInChat(topic) {
    const target = chatForMaterialTarget(topic)
    if (target) navigate(target.path, { state: target.state })
  }

  return {
    status,
    panel,
    materialId,
    selectedTopicId,
    pickMaterial,
    selectTopic,
    startTopicQuiz,
    askTopicInChat,
    retry: () => setAttempt((value) => value + 1),
  }
}

function leaveIfExpired(error, navigate) {
  if (!isSessionExpired(error)) return false
  endSession()
  navigate('/', { replace: true })
  return true
}