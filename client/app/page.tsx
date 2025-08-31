// app/page.tsx (Next.js 13+)
"use client";

import { useState } from "react";
import axios from "axios";
import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";
import ResultCard from "@/components/ResultCard";


export default function Home() {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState([]);
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSearch = async () => {
    if (!query.trim()) return;
    setLoading(true);
    try {
      const res = await fetch("http://localhost:8000/search", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ query }),
      });
      const data = await res.json();
      setMessage(data.message);
      if (data.results) {
        setResults(data.results);
      }
      console.log(results)
    } catch (err) {
      console.error(err);
    }
    setLoading(false);
  };

  return (
    <main className="flex flex-col items-center justify-center min-h-screen bg-base-200 p-6">
      <h1 className="text-3xl font-bold mb-6">🔍 Intent-Based Product Search</h1>
      <div className="flex w-full max-w-xl gap-2">
        <Input
          placeholder="Ask me anything..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
        />
        <Button onClick={handleSearch} disabled={loading}>
          {loading ? "Searching..." : "Search"}
        </Button>
      </div>

      <div className="mt-8 w-full grid grid-cols-3 gap-10 container">
        {results.length === 0 && !loading && <p className="text-gray-500"> <span className="text-xl font-bold block text-blue-400">{message}</span> <span>No results yet.</span></p>}
        {results.map((item, idx) => (
          <ResultCard key={idx} data={item} />
        ))}
      </div>
    </main>
  );
}
