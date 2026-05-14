import { useState } from "react"

import api from "../services/api"
import { parseSkillsInput } from "../utils/skills"

const useResumeAnalyzer = () => {
  const [result, setResult] = useState(null)
  const [error, setError] = useState("")
  const [loading, setLoading] = useState(false)

  const analyzeResume = async (file, requiredSkillsInput) => {
    setError("")
    setResult(null)

    if (!file) {
      setError("Select a resume file before submitting.")
      return
    }

    const requiredSkills = parseSkillsInput(requiredSkillsInput)
    if (requiredSkills.length === 0) {
      setError("Enter at least one required skill.")
      return
    }

    setLoading(true)

    try {
      const formData = new FormData()
      formData.append("resume", file)
      formData.append("required_skills", requiredSkills.join(", "))

      const response = await api.post("/analyze", formData, {
        headers: { "Content-Type": "multipart/form-data" }
      })

      setResult(response.data)
    } catch (err) {
      const message = err?.response?.data?.detail || "Analysis failed. Try again."
      setError(message)
    } finally {
      setLoading(false)
    }
  }

  return { analyzeResume, result, error, loading }
}

export default useResumeAnalyzer
