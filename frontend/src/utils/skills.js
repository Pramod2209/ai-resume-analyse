export const parseSkillsInput = (input) => {
  if (!input) {
    return []
  }

  return input
    .split(/[,;\n]/)
    .map((skill) => skill.trim().toLowerCase())
    .filter(Boolean)
}
