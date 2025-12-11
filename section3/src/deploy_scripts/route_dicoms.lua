--[[
route_dicoms.lua

Orthanc Lua script for auto-routing DICOM studies to the AI module.

This script is executed by Orthanc whenever a new study is received.
It automatically forwards the study to the AI module's DICOM listener.

Installation:
1. Copy this file to Orthanc's configuration directory
2. Edit orthanc.json to include:
   "LuaScripts": ["route_dicoms.lua"]
3. Restart Orthanc

Reference: https://book.orthanc-server.com/users/lua.html
--]]

-- Configuration
AI_MODULE_AET = "HIPPOCAMPUSAI"
AI_MODULE_HOST = "127.0.0.1"
AI_MODULE_PORT = 4243

-- TASK: Update these settings if your AI module uses different connection parameters

function OnStoredInstance(instanceId, tags, metadata, origin)
   --[[
   This function is called by Orthanc when a DICOM instance is stored.
   
   Args:
       instanceId: Orthanc internal ID for the instance
       tags: DICOM tags of the instance
       metadata: Metadata about the instance
       origin: Origin of the instance (e.g., "DicomProtocol", "RestApi")
   --]]
   
   -- Only auto-route studies received via DICOM protocol
   if origin["RequestOrigin"] ~= "DicomProtocol" then
      return
   end
   
   -- Log the received instance
   print("Received DICOM instance: " .. instanceId)
   print("  Patient: " .. tags["PatientName"])
   print("  Study: " .. tags["StudyDescription"])
   print("  Series: " .. tags["SeriesDescription"])
   
   -- TASK: Optional - Filter for specific series
   -- Example: Only route studies with "HippoCrop" in the series description
   -- if string.find(tags["SeriesDescription"], "HippoCrop") then
   --    print("  --> Routing to AI module (HippoCrop series detected)")
   -- else
   --    print("  --> Skipping (not a HippoCrop series)")
   --    return
   -- end
   
   -- Get the parent study ID
   local studyId = tags["StudyInstanceUID"]
   
   -- Send the entire study to AI module
   -- Note: We route at study level to ensure all series are available
   print("  --> Routing study to AI module: " .. AI_MODULE_AET)
   
   -- TASK: Implement routing logic
   -- Use Orthanc's built-in routing functionality
   -- The actual routing happens via Orthanc's modalities configuration
   
   -- To enable auto-routing, you need to:
   -- 1. Define the AI module as a modality in orthanc.json:
   --    "DicomModalities": {
   --       "HIPPOCAMPUSAI": ["HIPPOCAMPUSAI", "127.0.0.1", 4243]
   --    }
   -- 
   -- 2. Use SendToModality to route the study
   --    SendToModality(studyId, "HIPPOCAMPUSAI")
   
   -- Uncomment when ready:
   -- local success = SendToModality(studyId, AI_MODULE_AET)
   -- if success then
   --    print("  SUCCESS: Study routed to AI module")
   -- else
   --    print("  ERROR: Failed to route study to AI module")
   -- end
end


function Initialize()
   --[[
   Called when Orthanc starts or when the Lua script is reloaded.
   --]]
   print("===========================================")
   print("Hippocampus AI - DICOM Routing Script")
   print("===========================================")
   print("AI Module Configuration:")
   print("  AE Title: " .. AI_MODULE_AET)
   print("  Host: " .. AI_MODULE_HOST)
   print("  Port: " .. AI_MODULE_PORT)
   print("")
   print("Auto-routing enabled.")
   print("Studies will be forwarded to AI module.")
   print("===========================================")
end


function Finalize()
   --[[
   Called when Orthanc shuts down.
   --]]
   print("Hippocampus AI routing script stopped.")
end


