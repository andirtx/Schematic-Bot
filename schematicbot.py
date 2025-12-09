import discord
from discord.ext import commands

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# ---- SCHEMATIC LIST (NAME → DATEI) ----
SCHEMATICS = {
    "16 Module McDs Bamboo Farm": "16_module_bamboo.litematic",
    "16 Module McDs Fungus Farm": "16_module_fungus.litematic",
    "18 Module McDonalds Farm": "18_module.litematic",
    "20 Module Bone Meal McDs Farm": "20_module_bonemeal.litematic",
    "32 Module McDs Fungus Farm": "32_module_fungus.litematic",
    "36 Module McDonalds Farm": "36_module.litematic"
}

# ---- DROPDOWN ----
class SchematicSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(label=name, description=f"Download {name}")
            for name in SCHEMATICS.keys()
        ]

        super().__init__(
            placeholder="Choose a schematic...",
            min_values=1,
            max_values=1,
            options=options
        )

    async def callback(self, interaction: discord.Interaction):
        selected = self.values[0]                      # Name
        file_name = SCHEMATICS[selected]               # Datei
        file_path = f"./{file_name}"

        file = discord.File(file_path, filename=file_name)

        embed = discord.Embed(
            title="Schematic Download",
            description=f"**{selected}**\n\nDownload ready!",
            color=discord.Color.green()
        )

        await interaction.response.send_message(
            embed=embed,
            file=file,
            ephemeral=True
        )

# ---- VIEW ----
class SchematicView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(SchematicSelect())

# ---- COMMAND ----
@bot.tree.command(name="schematics", description="Öffnet das Schematic-Auswahlmenü")
async def schematics(interaction: discord.Interaction):
    view = SchematicView()

    await interaction.response.send_message(
        "Choose the schematic you want:",
        view=view,
        ephemeral=True
    )

# ---- READY EVENT ----
@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Bot ist online als {bot.user}")

# ---- START ----
bot.run("YOUR_BOT_TOKEN")