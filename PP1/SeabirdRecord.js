class SeabirdRecord {
    
    constructor(Transect_Number, Transect_Name, Year, Species_code, Total_bird_count, Total_transect_distance_surveyed_km) {
        
        // Project variable names
        this.Transect_Number = Transect_Number;
        this.Transect_Name = Transect_Name;
        this.Species_code = Species_code;

        // Number parsing here
        this.Year = parseInt(Year, 10);
        this.Total_bird_count = parseInt(Total_bird_count, 10);
        this.Total_transect_distance_surveyed_km = parseFloat(Total_transect_distance_surveyed_km);
    }

    getFormattedOutput() {
        // Output method magic
        return (
            `T#${this.Transect_Number.padStart(2)} | ` +
            `Name: ${this.Transect_Name.padEnd(20)} | ` +
            `Year: ${String(this.Year)} | ` +
            `Count: ${String(this.Total_bird_count).padStart(5)} birds | ` +
            `Distance: ${this.Total_transect_distance_surveyed_km.toFixed(2).padStart(6)} km`
        );
    }
}

// Export class object
module.exports = SeabirdRecord; 