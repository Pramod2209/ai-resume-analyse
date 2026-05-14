import { useState } from "react"

import useResumeAnalyzer from "../hooks/useResumeAnalyzer"
import ResultCard from "./ResultCard"

function UploadResume() {
    const [file, setFile] = useState(null)
    const [requiredSkills, setRequiredSkills] = useState("")

    const { analyzeResume, result, error, loading } = useResumeAnalyzer()

    const handleUpload = async () => {
        await analyzeResume(file, requiredSkills)
    }

    return (
        <div className="bg-gray-800 p-8 rounded-xl shadow-lg w-full max-w-xl">

            <h1 className="text-3xl font-bold mb-6 text-center">
                AI Resume Analyzer
            </h1>

            <div className="mb-4">
                <label className="block text-sm font-semibold mb-2">
                    Upload resume (PDF or DOCX)
                </label>
                <input
                    type="file"
                    onChange={(e) => setFile(e.target.files[0])}
                    className="w-full"
                />
            </div>

            <div className="mb-4">
                <label className="block text-sm font-semibold mb-2">
                    Required skills (comma separated)
                </label>
                <textarea
                    rows="3"
                    value={requiredSkills}
                    onChange={(e) => setRequiredSkills(e.target.value)}
                    placeholder="Python, AWS, React"
                    className="w-full rounded-md bg-gray-900 border border-gray-700 px-3 py-2"
                />
            </div>

            <button
                onClick={handleUpload}
                disabled={loading}
                className="bg-blue-500 px-4 py-2 rounded-lg w-full disabled:opacity-70"
            >
                {loading ? "Analyzing..." : "Analyze Resume"}
            </button>

            {error && (
                <p className="text-red-300 mt-4 text-sm">
                    {error}
                </p>
            )}

            {result && <ResultCard result={result} />}
        </div>
    )
}

export default UploadResume
