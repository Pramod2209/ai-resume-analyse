function ResultCard({ result }) {

    const hasSuggestions = result.suggestions && result.suggestions.length > 0
    const hasMissing = result.missing_skills && result.missing_skills.length > 0
    const hasMatched = result.matched_skills && result.matched_skills.length > 0

    return (
        <div className="mt-6 bg-gray-700 p-4 rounded-lg">

            <h2 className="text-xl font-bold mb-3">
                Resume Analysis
            </h2>

            <p>
                <strong>Candidate:</strong> {result.candidate_name}
            </p>

            <p className="mt-2">
                <strong>ATS score:</strong> {result.ats_score}%
            </p>

            <p className="mt-4">
                <strong>Matched skills:</strong>
            </p>

            {hasMatched ? (
                <ul className="list-disc ml-6">
                    {result.matched_skills.map((skill, index) => (
                        <li key={index}>{skill}</li>
                    ))}
                </ul>
            ) : (
                <p className="text-sm text-gray-300">No matches yet.</p>
            )}

            <p className="mt-4">
                <strong>Missing skills:</strong>
            </p>

            {hasMissing ? (
                <ul className="list-disc ml-6">
                    {result.missing_skills.map((skill, index) => (
                        <li key={index}>{skill}</li>
                    ))}
                </ul>
            ) : (
                <p className="text-sm text-gray-300">Great match.</p>
            )}

            {hasSuggestions && (
                <div className="mt-4">
                    <p>
                        <strong>Suggestions:</strong>
                    </p>
                    <ul className="list-disc ml-6">
                        {result.suggestions.map((suggestion, index) => (
                            <li key={index}>{suggestion}</li>
                        ))}
                    </ul>
                </div>
            )}

        </div>
    )
}

export default ResultCard
