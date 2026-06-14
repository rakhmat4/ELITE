#!/usr/bin/env python3
"""
CLI Blackbox Integration untuk AI Agent
Memungkinkan eksekusi query dan batch processing via command line
"""

import typer
import json
import sys
from typing import Optional, List
from pathlib import Path
from datetime import datetime
import requests
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
import os
from dotenv import load_dotenv

load_dotenv()

app = typer.Typer(
    help="🤖 PT Mayora AI Agent CLI - Blackbox Integration",
    pretty_exceptions_enable=False
)
console = Console()

# Configuration
API_URL = os.getenv("API_URL", "http://localhost:8000")
BLACKBOX_API_KEY = os.getenv("BLACKBOX_API_KEY", "")
WORKSPACE = os.getenv("BLACKBOX_WORKSPACE", "mayora-ai-agent")

class APIClient:
    """Client untuk komunikasi dengan AI Agent API"""
    
    def __init__(self, base_url: str = API_URL):
        self.base_url = base_url
        self.session = requests.Session()
    
    def ask_question(self, question: str, modules: Optional[List[str]] = None) -> dict:
        """Tanya ke AI Assistant"""
        try:
            response = self.session.post(
                f"{self.base_url}/api/v1/chat/ask",
                json={
                    "question": question,
                    "modules": modules or []
                }
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            console.print(f"[red]Error:[/red] {str(e)}")
            return {}
    
    def list_modules(self, category: Optional[str] = None) -> list:
        """List semua modul"""
        try:
            params = {}
            if category:
                params["category"] = category
            response = self.session.get(
                f"{self.base_url}/api/v1/modules/",
                params=params
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            console.print(f"[red]Error:[/red] {str(e)}")
            return []
    
    def list_sops(self) -> list:
        """List semua SOP"""
        try:
            response = self.session.get(f"{self.base_url}/api/v1/sop/")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            console.print(f"[red]Error:[/red] {str(e)}")
            return []
    
    def search(self, query: str, limit: int = 10) -> list:
        """Semantic search"""
        try:
            response = self.session.post(
                f"{self.base_url}/api/v1/search/semantic",
                params={"query": query, "limit": limit}
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            console.print(f"[red]Error:[/red] {str(e)}")
            return []

client = APIClient()

# Commands

@app.command()
def ask(
    question: str = typer.Argument(..., help="Pertanyaan untuk AI Assistant"),
    modules: Optional[str] = typer.Option(None, help="Module IDs dipisahkan koma"),
    json_output: bool = typer.Option(False, "--json", help="Output dalam format JSON")
):
    """Tanya AI Assistant"""
    with console.status("[bold green]Memproses pertanyaan..."):
        module_list = modules.split(",") if modules else None
        result = client.ask_question(question, module_list)
    
    if json_output:
        console.print_json(data=result)
    else:
        if result:
            console.print(Panel(result.get("answer", ""), title="🤖 Jawaban AI", border_style="green"))
            
            if result.get("sources"):
                table = Table(title="Sumber Referensi")
                table.add_column("Module", style="cyan")
                table.add_column("Relevance", style="magenta")
                for source in result["sources"]:
                    table.add_row(
                        source.get("title", ""),
                        f"{source.get('relevance', 0)*100:.0f}%"
                    )
                console.print(table)
            
            if result.get("confidence"):
                confidence = result["confidence"] * 100
                console.print(f"\n[yellow]Confidence:[/yellow] {confidence:.0f}%")

@app.command()
def modules(
    category: Optional[str] = typer.Option(None, help="Filter by category"),
    json_output: bool = typer.Option(False, "--json", help="Output dalam format JSON")
):
    """List semua modul training"""
    with console.status("[bold green]Mengambil modul..."):
        modules_list = client.list_modules(category)
    
    if json_output:
        console.print_json(data=modules_list)
    else:
        if modules_list:
            table = Table(title="Modul Training Tersedia")
            table.add_column("ID", style="cyan")
            table.add_column("Title", style="green")
            table.add_column("Category", style="magenta")
            table.add_column("Status", style="yellow")
            
            for mod in modules_list:
                table.add_row(
                    mod.get("id", ""),
                    mod.get("title", ""),
                    mod.get("category", ""),
                    mod.get("status", "")
                )
            console.print(table)

@app.command()
def sops(json_output: bool = typer.Option(False, "--json", help="Output dalam format JSON")):
    """List semua SOP"""
    with console.status("[bold green]Mengambil SOP..."):
        sops_list = client.list_sops()
    
    if json_output:
        console.print_json(data=sops_list)
    else:
        if sops_list:
            table = Table(title="SOP & Panduan Operasional")
            table.add_column("ID", style="cyan")
            table.add_column("Title", style="green")
            table.add_column("Steps", style="magenta")
            
            for sop in sops_list:
                steps_count = len(sop.get("steps", []))
                table.add_row(
                    sop.get("id", ""),
                    sop.get("title", ""),
                    str(steps_count)
                )
            console.print(table)

@app.command()
def search(
    query: str = typer.Argument(..., help="Query untuk pencarian"),
    limit: int = typer.Option(10, help="Jumlah hasil"),
    json_output: bool = typer.Option(False, "--json", help="Output dalam format JSON")
):
    """Semantic search dalam knowledge base"""
    with console.status("[bold green]Mencari..."):
        results = client.search(query, limit)
    
    if json_output:
        console.print_json(data=results)
    else:
        if results:
            table = Table(title=f"Hasil Pencarian: {query}")
            table.add_column("Type", style="cyan")
            table.add_column("Title", style="green")
            table.add_column("Relevance", style="magenta")
            
            for result in results:
                table.add_row(
                    result.get("type", ""),
                    result.get("title", ""),
                    f"{result.get('relevance', 0)*100:.0f}%"
                )
            console.print(table)

@app.command()
def batch(
    file: Path = typer.Argument(
        ...,
        help="File JSON dengan daftar pertanyaan",
        exists=True
    ),
    output: Optional[Path] = typer.Option(None, help="File output hasil")
):
    """Proses batch pertanyaan dari file JSON"""
    try:
        with open(file, "r", encoding="utf-8") as f:
            questions = json.load(f)
        
        if not isinstance(questions, list):
            console.print("[red]Error:[/red] File harus berisi array pertanyaan")
            return
        
        results = []
        with console.status("[bold green]Memproses batch...") as status:
            for i, question in enumerate(questions, 1):
                status.update(f"[bold green]Memproses {i}/{len(questions)}...")
                
                if isinstance(question, str):
                    result = client.ask_question(question)
                    results.append({
                        "question": question,
                        "answer": result.get("answer", "")
                    })
        
        if output:
            with open(output, "w", encoding="utf-8") as f:
                json.dump(results, f, ensure_ascii=False, indent=2)
            console.print(f"[green]✓[/green] Hasil disimpan ke {output}")
        else:
            console.print_json(data=results)
        
        console.print(f"[green]Selesai:[/green] {len(results)} pertanyaan diproses")
    
    except json.JSONDecodeError:
        console.print("[red]Error:[/red] File JSON tidak valid")
    except Exception as e:
        console.print(f"[red]Error:[/red] {str(e)}")

@app.command()
def health():
    """Check health status API"""
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        response.raise_for_status()
        data = response.json()
        console.print(Panel(
            f"Status: [green]{data.get('status')}[/green]",
            title="💊 API Health",
            border_style="green"
        ))
    except Exception as e:
        console.print(Panel(
            f"Status: [red]offline[/red]",
            title="💊 API Health",
            border_style="red"
        ))

@app.command()
def config():
    """Show current configuration"""
    table = Table(title="Configuration")
    table.add_column("Key", style="cyan")
    table.add_column("Value", style="green")
    
    table.add_row("API URL", API_URL)
    table.add_row("Workspace", WORKSPACE)
    table.add_row("Blackbox Key", "*" * 10 if BLACKBOX_API_KEY else "Not Set")
    
    console.print(table)

if __name__ == "__main__":
    app()
