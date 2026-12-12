import { type FormEvent, useState } from "react"
import { apiRequest } from "../services/api"

export default function HelloForm() {
  const [name, setName] = useState("")
  const [message, setMessage] = useState("")
  const [error, setError] = useState("")

  async function handleSubmit(e: FormEvent) {
    e.preventDefault()
    setError("")
    setMessage("")

    try {
      const params = new URLSearchParams({ name: name || "World" })

      const data = await apiRequest<{ message: string }>(
        `/hello?${params}`,
      )

      setMessage(data.message)
    } catch (err) {
      setError(
        err instanceof Error ? err.message : "Something went wrong",
      )
    }
  }

  return (
    <section>
      <h2>Say Hello</h2>

      <form onSubmit={handleSubmit}>
        <input
          value={name}
          onChange={(e) => setName(e.target.value)}
          placeholder="Your name"
        />

        <button type="submit">Say hello</button>
      </form>

      {message && <p>{message}</p>}
      {error && <p className="error">{error}</p>}
    </section>
  )
}