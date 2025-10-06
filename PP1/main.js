const fs = require('fs');
const path = require('path');
const readline = require('readline');

const SeabirdRecord = require('./SeabirdRecord');

// Author name var
const AUTHOR_FULL_NAME = "My Fun Name"; 

// Data store var
const DATA_STORE = []; 

const DATA_FILE_NAME = "pacific_rim_nrp_coastalmarine_seabird_populations_1994-2017_data.csv";
const DATA_FILE_PATH = path.join(__dirname, DATA_FILE_NAME);

function displayHeader() {
    console.log("=================================================================================================");
    console.log(`CST8002 Project 1 | Author: ${AUTHOR_FULL_NAME}`);
    console.log("=================================================================================================");
    console.log("Reading data now...");
}

async function loadData() {
    // Exception handling block
    try {
        const fileStream = fs.createReadStream(DATA_FILE_PATH);
        
        const rl = readline.createInterface({
            input: fileStream,
            crlfDelay: Infinity
        });

        // Skip two lines
        let linesToSkip = 2; 
        
        // Loop over lines
        for await (const line of rl) {
            if (linesToSkip > 0) {
                linesToSkip--;
                continue; 
            }
            
            const parts = line.split(','); 

            // Check column count
            if (parts.length === 6) {
                // Create object here
                const record = new SeabirdRecord(
                    parts[0].trim(),
                    parts[1].trim(),
                    parts[2].trim(),
                    parts[3].trim(),
                    parts[4].trim(),
                    parts[5].trim()
                );
                
                DATA_STORE.push(record);
            }
        }
        
        console.log(`\n✅ Done loading records!`);

    } catch (error) {
        // File not found
        if (error.code === 'ENOENT') {
            console.error(`\n🛑 ERROR: File Missing!`);
        } else {
            console.error("\n🛑 An unexpected error:", error.message);
        }
        process.exit(1); 
    }
}


function outputData() {
    console.log("\n=================================================================================================");
    console.log(`                                 SEABIRD DATA SNAPSHOT                                          `);
    console.log("=================================================================================================");
    
    // Loop for output
    DATA_STORE.forEach((record, index) => {
        console.log(`[${(index + 1).toString().padStart(3)}] ${record.getFormattedOutput()}`);
    });

    console.log("=================================================================================================");
}

async function main() {
    displayHeader(); 
    await loadData();
    outputData();
}

// Run the script
main();