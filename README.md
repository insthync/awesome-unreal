# Awesome Unreal [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

Open-source plugins, tools, assets, templates, and learning resources for Unreal Engine.

## Contents

- [Plugins](#plugins)
  - [AI & Machine Learning](#ai--machine-learning)
  - [Audio & Voice](#audio--voice)
  - [Data, Serialization & Databases](#data-serialization--databases)
  - [Editor](#editor)
  - [Gameplay & Ability Systems](#gameplay--ability-systems)
  - [Graphics, Animation & VFX](#graphics-animation--vfx)
  - [Movement, Camera & Physics](#movement-camera--physics)
  - [Networking & Online Services](#networking--online-services)
  - [Platform & XR](#platform--xr)
  - [Scripting & Nodes](#scripting--nodes)
  - [UI & Localization](#ui--localization)
  - [Utilities](#utilities)
  - [World & Environment](#world--environment)
- [Tools & Integrations](#tools--integrations)
  - [Build, CI & Containers](#build-ci--containers)
  - [IDE & DCC Extensions](#ide--dcc-extensions)
  - [Diagnostics, Modding & Web Tools](#diagnostics-modding--web-tools)
- [Engine Forks](#engine-forks)
  - [Engine Builds & Language Integrations](#engine-builds--language-integrations)
- [Assets & Media](#assets--media)
  - [Terrain, 3D & Materials](#terrain-3d--materials)
- [Templates & Sample Projects](#templates--sample-projects)
  - [Project & Plugin Templates](#project--plugin-templates)
  - [Sample Games & Systems](#sample-games--systems)
- [Documentation & Learning](#documentation--learning)
  - [Guides, Cheat Sheets & Reference](#guides-cheat-sheets--reference)

## Plugins

### AI & Machine Learning

- [BTUtilityPlugin](https://github.com/kamrann/BTUtilityPlugin) - Extension to engine behavior tree system, adding utility-based selection nodes - Plugin version.
- [charisma-sdk-unreal](https://github.com/charisma-ai/charisma-sdk-unreal) - Charisma SDK for Unreal Engine 4.
- [MiaIA Studio](https://github.com/Agosillo/MiaIA) - An open-source Unreal Engine 5 IDE for visualizing, inspecting, and debugging neural networks in interactive 2D and 3D.
- [MindMaker](https://github.com/krumiaa/MindMaker) - UE4 Machine Learning Toolkit.
- [Reasonable Planning AI](https://github.com/hollsteinm/ReasonablePlanningAI) - Utility reasoning with Goal Oriented Action Planning executed in Unreal Engine.
- [tensorflow-ue4](https://github.com/getnamo/TensorFlow-Unreal) - TensorFlow plugin for Unreal Engine 4.
- [tensorflow2-ue4-ar](https://github.com/Allysony/tensorflow2-ue4-ar) - Augmented Reality Computer Vision Application using TensorFlow 2 and the Unreal Engine 4.23.
- [ue5-automation](https://github.com/miracle1814/ue5-automation) - AI-driven UE5 Blueprint automation: node-level graph authoring, compile diagnostics, PIE runtime verification, and task-level undo. Supports UE 5.1 and 5.8 with prebuilt bridge DLLs.
- [UELlama](https://github.com/mika314/UELlama) - Llama plugin for Unreal Engine 5.
- [Unreal-MCP](https://github.com/IvanMurzak/Unreal-MCP) - Open-source MCP server connecting AI agents (Claude, Cursor, GitHub Copilot, Gemini, and more) to Unreal Engine 5.7, editor and runtime (C++ plugin + .NET sidecar).
- [unrealcv](https://github.com/unrealcv/unrealcv) - Connecting Computer Vision to Unreal Engine.

### Audio & Voice

- [Level Sequencer Audio Trimmer](https://github.com/JanSeliv/LevelSequencerAudioTrimmer) - A plugin that trims and reimports all audio assets in a level sequence to reduce project size.
- [XJ music](https://github.com/xjmusic/UnrealPlugin) - Plugin for Unreal Engine. XJ is the first end-to-end solution for adaptive music in video games built specifically and only for music, enabling composers to realize new possibilities.

### Data, Serialization & Databases

- [DataConfig](https://github.com/slowburn-dev/DataConfig) - Serialization framework for Unreal Engine Property System that just works!
- [MySQLConnectorUE4Plugin](https://github.com/KhArtNJava/MySQLConnectorUE4Plugin) - MySQL Database Connector Plugin for Unreal Engine 4.
- [RuntimeMeshLoader](https://github.com/Chrizey91/RuntimeMeshLoader) - A pluging for Unreal Engine 4, which allows to import meshes during runtime.
- [Seele-art-unreal](https://github.com/SeeleAI/Seele-art-unreal) - Unreal Engine 5 Editor plugin for importing validated Seele Web FBX and texture transfers into local projects.
- [ServerRecast](https://github.com/darkwere/ServerRecast) - UE4 plugin for navmesh export.
- [SPUD](https://github.com/sinbad/SPUD) - Steve's Persistent Unreal Data library.
- [SQLite3UE4](https://github.com/KhArtNJava/SQLite3UE4) - SQLite3 Database Plugin for Unreal Engine 4.
- [ue4_runtimeimageloader](https://github.com/RaiaN/RuntimeImageLoader) - Load images and GIFs into Unreal Engine at runtime without hitches.
- [ue4-export-nav-data](https://github.com/hxhb/ue4-export-nav-data) - Export ue4 navigation data to outside.
- [ue4-protobuf](https://github.com/hxhb/ue4-protobuf) - This is an Unreal Engine 4 plugin that integrates Protobuf into the project without requiring you to add system PATH or anything else.
- [UEAssimp](https://github.com/irajsb/UE4_Assimp) - Assimp Mesh Importer for UE.
- [unreal-bp-csv-parsing](https://github.com/Incanta/unreal-bp-csv-parsing) - Unreal Engine plugin that adds CSV parsing blueprint nodes.

### Editor

- [Asset to Text](https://sidewalk.reelary.app/asset-to-text) - Free editor plugin: right-click Blueprints or Data Tables and copy them as Markdown text (graphs as pseudo-code in execution order, tables as Markdown tables) to paste into a chat or a coding agent. UE 5.6-5.8, Windows and macOS.
- [Editor-Camera-Position](https://github.com/zompi2/EditorCameraPositionUE4) - Editor plugin for convenient control of camera position in the editor view.
- [Function Picker](https://github.com/JanSeliv/FunctionPicker) - A plugin that allows to choose a function right in the property from any blueprint or asset.
- [Hermes](https://github.com/jorgenpt/Hermes) - An Unreal Engine plugin that allows direct (deep) links into the UE4 editor.
- [Houdini Agent](https://github.com/Kazama-Suichiku/Houdini-Agent) - Open-source AI agent for Unreal Editor (and Houdini): edits Blueprint graphs, Widget Blueprints (UMG), materials, landscapes, PCG, Niagara and C++ classes in a live editor, compiles and reads back errors, renders screenshots to check its work, with batch rollback and checkpoints. UE 5.5+.
- [MDHarbor](https://github.com/OKKU-Okuda/MDHarbor) - Link Markdown specs to Blueprint functions and C++ properties, jump from assets back to the exact line, and find linked specs via Unreal MCP. UE 5.9, MIT.
- [MDMetaDataEditor](https://github.com/DoubleDeez/MDMetaDataEditor) - Unreal Engine 5.1+ plugin to enable editing meta data of Blueprint Properties, Functions, and Function and Event Parameters.
- [prefabricator-ue4](https://github.com/coderespawn/prefabricator-ue4) - Prefabricator - Prefab plugin for Unreal Engine 4.
- [ProjectExodus](https://github.com/NegInfinity/ProjectExodus) - Project Exodus - Unity to Unreal scene/project transfer tool.
- [RedTalaria](https://github.com/cdpred/RedTalaria) - An Unreal Engine plugin providing a set of Hermes endpoints.
- [RemEditorUtilities](https://github.com/RemRemRemRe/RemEditorUtilities) - Utilities for editor customization.
- [TypeMigrator](https://github.com/1SHAMAY1/Plugin-TypeMigrator) - UE 5.8+ editor plugin that exports Blueprints (CDO diffs, SCS, K2Node metadata) to Schema v2 JSON for automated analysis and C++ migration workflows (MIT).
- [UE4-Node-Graph-Assistant](https://github.com/pdlogingithub/UE4-Node-Graph-Assistant) - A plugin to help you to create node graph faster and easier in Unreal Engine 4.
- [UEAgent](https://github.com/CarlxsMG/UEAgent) - MCP server built into the editor: 2,000+ tools that let AI agents like Claude Code create and edit Blueprints, materials, levels, Niagara and animation, with every change read back and verified.
- [Validate All Assets](https://github.com/1SHAMAY1/Plugin-ValidateAllAssets) - UE 5.8+ editor asset validator for corrupt assets, broken references, circular dependencies, redirectors, and multi-convention naming rules with incremental caching (MIT).

### Gameplay & Ability Systems

- [Arc Activities](https://github.com/punyhumangames/ArcActivities) - An Activity and Quest system with a custom editor graph for creating gameplay activities for UE5.
- [ArticyImporterForUnreal](https://github.com/ArticySoftware/Articy3ImporterForUnreal) - Articy Importer plugin for the Unreal Engine 4.
- [Artillery](https://github.com/OversizedSunCoreDev/ArtilleryEco) - Determinism, abilities, threaded input processing, and state management primitives married to a core set of basic tools used to bind to a weapon, character, entity, effect, or actor in a compositional and elegant way.
- [Dialogue System](https://gitlab.com/NotYetGames/DlgSystem) - The Dialogue System Plugin allows you to create simple as well as multi-branch dialogoues with the help of a graph editor.
- [Gameplay Interaction Framework](https://github.com/1SHAMAY1/Plugin-GameplayInteractionFramework) - UE 5.8+ replicated interaction framework with atomic contention locks, TTL lease expiration, and latency-compensated hold validation (MIT).
- [Gameplay Inventory Framework](https://github.com/1SHAMAY1/Plugin-GameplayInventoryFramework) - UE 5.8+ fragment-based inventory framework using PrimaryDataAssets and per-instance dynamic parameter isolation (MIT).
- [Gameplay Quest Framework](https://github.com/1SHAMAY1/Plugin-GameplayQuestFramework) - UE 5.8+ zero-tick quest framework powered by inverted GameplayTag event routing and FastArraySerializer deltas (MIT).
- [Meta Cheat Manager](https://github.com/JanSeliv/MetaCheatManager) - A plugin that allows to call cheats with custom meta names from the console command.
- [mod.io](https://github.com/modio/modio-ue) - Unreal Engine Plugin for easily integrating mod.io into your game - the UGC management service for game developers.
- [MounteaDialogueSystem](https://github.com/Mountea-Framework/MounteaDialogueSystem) - Modular dialogue system plugin for Unreal Engine.
- [RemAbilityUtility](https://github.com/RemRemRemRe/RemAbilityUtility) - Utilities for gameplay ability system.
- [SUQS](https://github.com/sinbad/SUQS) - Steve's Unreal Quest System: data-driven quest system for UE4.
- [ue4-targetsystemplugin](https://github.com/mklabs/ue4-targetsystemplugin) - UE4 Dark Souls inspired Camera Lock On / Targeting system plugin.
- [WeaponTrace-Unreal](https://github.com/getnamo/WeaponTrace-Unreal) - WeaponTracing plugin for reliable melee combat.

### Graphics, Animation & VFX

- [acl-ue4-plugin](https://github.com/nfrechette/acl-ue4-plugin) - The official Animation Compression Library Unreal Engine 4 plugin.
- [GhostMeshPlugin](https://github.com/NoahZuo/GhostMeshPlugin) - This is a UE4 plugin that can create ghost mesh in Unreal Engine 4.
- [NiagaraUIRenderer](https://github.com/SourySK/NiagaraUIRenderer) - Niagara UI Renderer | Free Plugin for Unreal Engine.
- [RealtimeMeshComponent](https://github.com/TriAxis-Games/RealtimeMeshComponent) - Unreal Engine 5 plugin component for rendering runtime generated content.

### Movement, Camera & Physics

- [ALS-Community](https://github.com/PanicPetal/ALS-Community) - Replicated and optimized community version of Advanced Locomotion System V4 for Unreal Engine 4.26 with additional bug fixes.
- [ALS-Refactored](https://github.com/Sixze/ALS-Refactored) - Completely reworked and improved C++ version of Advanced Locomotion System V4.
- [Box3DUnreal](https://github.com/alattanzio/Box3DUnreal) - Box3D Physics for Unreal Engine.
- [Character Locomotion System](https://github.com/1SHAMAY1/Plugin-CharacterLocomotionSystem) - UE 5.8+ multiplayer-replicated CharacterMovementComponent extension for parkour/locomotion states with compact bit-flag replication (MIT).
- [Enhanced Camera System](https://github.com/1SHAMAY1/Plugin-EnhancedCameraSystem) - UE 5.8+ modular push/pop camera stack driven by GameplayTag DataAssets with anti-clipping occlusion caching and smooth FOV/location/rotation blending (MIT).
- [Fresh Cooked Tweens](https://github.com/jdcook/fresh_cooked_tweens) - A tweening library for Unreal Engine that provide convenient curve equations to ease a value between a start and end, like a position, scale, color, anything you want to smoothly change.
- [GASP-ALS](https://github.com/PolygonHive/GASPALS) - Game Animation Sample with ALS Layering.
- [KawaiiPhysics](https://github.com/pafuhana1213/KawaiiPhysics) - Simple fake Physics for UnrealEngine4.
- [LeapUnreal](https://github.com/ultraleap/UnrealPlugin) - Leap Motion SDK for the Unreal Engine.
- [MallangPhysics](https://github.com/wjsekrud/MallangPhysics) - Soft body plugin for UE 5.6-5.8: hands and objects dent, bulge and drag skeletal and static meshes, and the flesh jiggles, computed on the GPU (MIT).
- [Morphs Player](https://github.com/JanSeliv/MorphsPlayer) - A plugin that allows to play Morph Targets directly on the animation track of your skeletal mesh.
- [Pawn](https://github.com/BoredEngineer/MMT_Plugin) - Machinery Modelling Toolkit (Plugin for UE4).
- [PBCharacterMovement](https://github.com/ProjectBorealis/PBCharacterMovement) - Https://GitHub.com/ProjectBorealis/PBCharacterMovement.
- [PredictedMovement](https://github.com/Vaei/PredictedMovement) - CMC extended for predicted abilities.
- [PsRealVehicle](https://github.com/PushkinStudio/PsRealVehicle) - The plugin for Unreal Engine 4 with simple force-driven vehicle simulation.
- [SMN2](https://github.com/Reddy-dev/SMN2) - Character Movement Network Prediction easily accessible in UE5 Blueprints!
- [Swipe](https://github.com/getsetgames/Swipe) - A plugin for Unreal Engine 4 that exposes swipes on mobile devices as events in blueprint.
- [UE4-CustomGravityPlugin](https://github.com/HoussineMehnik/UE4-CustomGravityPlugin) - Unreal Engine 4 : Custom Gravity Plugin.
- [UnrealJolt](https://github.com/Yadhu-S/UnrealJolt) - Jolt physics integration (Plugin) for Unreal Engine 5 (UE5).

### Networking & Online Services

- [AccelByte Unreal SDK](https://github.com/AccelByte/accelbyte-unreal-sdk-plugin) - Official AccelByte Gaming Services SDK for Unreal Engine (supports UE4 and UE5).
- [AdvancedSessionsPlugin](https://github.com/mordentral/AdvancedSessionsPlugin) - Advanced Sessions Plugin for UE4.
- [ble-utilities-unreal](https://github.com/NinevaStudios/ble-utilities-unreal) - This is Unreal Engine plugin that allows to scan for BLE devices with Cycling Power service running, connect to one of them and subscribe for its notifications.
- [colyseus-unreal](https://github.com/charisma-ai/colyseus-unreal) - Colyseus Multiplayer SDK for Unreal Engine.
- [Fetch](https://github.com/GDi4K/unreal-fetch) - A Simple HTTP client for Blueprints & JSON inspired by the Fetch API.
- [GGPOUE4](https://github.com/BwdYeti/GGPOUE) - Unreal Engine 4 plugin port of GGPO.
- [InfraworldRuntime](https://github.com/vizor-games/InfraworldRuntime) - A solution that enables Unreal Engine 4 to work with Google gRPC services from either C++ or Blueprints.
- [LocusReplicationGraph](https://github.com/locus84/LocusReplicationGraph) - Simple Unity Addressables Alternative That Supports Synchronized API And Memory Management.
- [mqtt-utilities-unreal](https://github.com/NinevaStudios/mqtt-utilities-unreal) - MqttUtilities is a plugin for Unreal Engine intended to expose MQTT client functionality to blueprints.
- [OWS](https://github.com/Dartanlla/OWS) - Open World Server system.
- [PsWebServer](https://github.com/PushkinStudio/PsWebServer) - Civet web server integration plugin for Unreal Engine 4.
- [RedwoodPlugins](https://github.com/RedwoodMMO/RedwoodPlugins) - Unreal plugins to support the Redwood Multiplayer Backend.
- [Socketer](https://github.com/How2Compute/Socketer) - A TCP socket blueprint library for Unreal Engine 4!
- [socketio-client-ue4](https://github.com/getnamo/SocketIOClient-Unreal) - Socket.io client plugin for Unreal Engine 4.
- [SplatterVault Unreal SDK](https://github.com/splattervault/unreal-sdk) - Player sign-in (guests, email, Steam, Meta Quest), player data, in-game store, and dedicated server helpers for Unreal Engine 5.
- [tcp-ue4](https://github.com/getnamo/TCP-Unreal) - Convenience TCP wrapper for Unreal Engine 4.
- [udp-ue4](https://github.com/getnamo/UDP-Unreal) - Convenience UDP wrapper for Unreal Engine 4.
- [UE-DSSPlugin](https://github.com/sha3sha3/UE-DSSPlugin) - Scalable MMO servers instantiation, dungeon instantiation and player balancing subsystem for Unreal Engine.
- [UE-EasyKafka](https://github.com/sha3sha3/UE-EasyKafka) - EasyKafka is a Kafka/Redpanda client sub-system for Unreal Engine. It supports producing and consuming records through blueprint and C++.
- [UE4GameJoltAPI](https://github.com/Ogniok/UE4GameJoltAPI) - A project including a plugin that allows you to use GameJolt's Game API to unlock achievements and post highscores to your GameJolt Page.
- [UE4GameLiftClientSDK](https://github.com/YetiTech-Studios/UE4GameLiftClientSDK) - Gamelift Client SDK for Unreal Engine 4.
- [UE4MasterServer](https://github.com/RyroNZ/UE4MasterServer) - This is a plugin for Unreal Engine 4 that adds server registration, deregistration etc with a master server.
- [UE4TcpSocketPlugin](https://github.com/CodeSpartan/UE4TcpSocketPlugin) - Tcp Socket Plugin facilitates communication with a TCP server in blueprints or in code.
- [UEWebsocket](https://github.com/kristjanvalur/UEWebsocket) - Unreal Engine 4 WebSocket plugin for both c++ and blueprint developer.
- [Unreal Engine 4 - GameJolt API Plugin](https://github.com/freezernick/ue-gjapi-core) - GameJolt API integration for Unreal Engine Blueprints.
- [Unreal-SignalR](https://github.com/FrozenStormInteractive/Unreal-SignalR) - SignalR client for Unreal Engine.
- [VaRest](https://github.com/ufna/VaRest) - REST API plugin for Unreal Engine 4 - we love restfull backend and JSON communications!
- [WhatsMyPublicIP-ue4-plugin](https://github.com/alexhajdu/WhatsMyPublicIP-ue4-plugin) - In case you need to get your public IP - this can help. C++ and Blueprints.

### Platform & XR

- [MobileUtils](https://github.com/gameDNAstudio/MobileUtils) - A plugin for Unreal Engine 4 that lets you integrate mobile utilities into your project.
- [OSVR-Unreal](https://github.com/OSVR/OSVR-Unreal) - OSVR plugin for Unreal Engine.
- [PsFacebookMobile](https://github.com/PushkinStudio/PsFacebookMobile) - Just a simple Unreal Engine 4 integration of Facebook authorization for mobile devices.
- [PsReplayKit](https://github.com/PushkinStudio/PsReplayKit) - Unreal Engine 4 plugin for iOS to record or stream video from the screen, and audio from the app and microphone.
- [VRExpansionPlugin](https://github.com/mordentral/VRExpansionPlugin) - A UE4 VR framework.

### Scripting & Nodes

- [kotlin-unreal](https://github.com/hiperbou/kotlin-unreal) - Use the amazing Kotlin language with Unreal Engine 4.
- [LuaMachine](https://github.com/rdeioris/LuaMachine) - Unreal Engine 4 Plugin for Lua APIs implementation.
- [NimForUE](https://github.com/jmgomez/NimForUE) - Nim plugin for UE5 with native performance, hot reloading and full interop that sits between C++ and Blueprints.
- [nimue4](https://github.com/pragmagic/nimue4) - Nim language integration for Unreal Engine 4.
- [puerts](https://github.com/Tencent/puerts) - Write your game with TypeScript in the ue4 or unity.
- [SilvervineUE4Lua](https://github.com/devcat-studio/SilvervineUE4Lua) - A Lua Scripting Plugin for Unreal Engine 4.
- [sluaunreal](https://github.com/Tencent/sluaunreal) - Lua dev plugin for Unreal Engine 4.
- [UnLua](https://github.com/Tencent/UnLua) - A feature-rich, easy-learning and highly optimized Lua scripting plugin for UE4.
- [Unreal-Magic-Nodes](https://github.com/BrUnOXaVIeRLeiTE/Unreal-Magic-Nodes) - Custom Kismet Node System that enables C++ code to be written on Blueprint Graphs.
- [unreal-rust](https://github.com/MaikKlein/unreal-rust) - Rust integration for Unreal Engine 5.
- [Unreal.hx](https://github.com/proletariatgames/unreal.hx) - Haxe Integration for Unreal.
- [Unreal.js](https://github.com/ncsoft/Unreal.js) - JavaScript runtime built for Unreal Engine 4.
- [UnrealCLR](https://github.com/nxrighthere/UnrealCLR) - Unreal Engine 4 .NET Core integration.
- [UnrealEnginePython](https://github.com/20tab/UnrealEnginePython) - Embed Python in Unreal Engine 4.

### UI & Localization

- [Common Frontend UI](https://github.com/1SHAMAY1/Plugin-CommonFrontendUI) - UE 5.8+ CommonUI frontend framework with data-driven settings menus, weak-pointer-safe async actions, and per-tab hybrid auto-save/buffered apply modes (MIT).
- [Custom Shape Button](https://github.com/JanSeliv/CustomShapeButton) - A plugin that allows the creation of buttons of any shape or form.
- [Easy Localization Tool](https://github.com/zompi2/UE4EasyLocalizationTool) - Introduces a way simpler method of localizing game by simply importing CSV file into engine's localization files.
- [FairyGUI-unreal](https://github.com/fairygui/FairyGUI-unreal) - A flexible UI framework for Unreal Engine.
- [FastSwitcher](https://github.com/gameDNAstudio/FastSwitcher) - Fast Switcher UMG for Unreal Engine 4 loads only the needed widget.
- [LocHub](https://github.com/DmVergasov/LocHub) - AI-assisted localization in the editor: translate with your own AI provider or a local model, auto-check format arguments and plural forms, review, and pull back into Unreal's archives (UE 5.6–5.8; source-available, free for non-commercial use).
- [MDFastBinding](https://github.com/DoubleDeez/MDFastBinding) - A versatile and performant alternative to property bindings for designer-friendly workflows in UE5.1+.
- [MeshWidgets](https://github.com/skeskinen/MeshWidgets) - UE 4.13 plugin for UMG & Slate widgets on StaticMesh surface.
- [Noesis/UE4Plugin](https://github.com/Noesis/UnrealPlugin) - NoesisGUI Integration to UE4.
- [React-UMG](https://github.com/ncsoft/React-UMG) - A React renderer for Unreal Motion Graphics With Unreal.js.
- [RemWidgetComponent](https://github.com/RemRemRemRe/RemWidgetComponent) - Component for user widget.
- [RemWidgetComponentEditor](https://github.com/RemRemRemRe/RemWidgetComponentEditor) - Editor customization for RemWidgetComponent.
- [Settings Widget Constructor](https://github.com/JanSeliv/SettingsWidgetConstructor) - A plugin that automatically generates a UI for your game settings.
- [UE-BUITween](https://github.com/benui-dev/UE-BUITween) - UI tweening library for Unreal Engine UMG widgets in C++.
- [UE4-BYGLocalization](https://github.com/BraceYourselfGames/UE-BYGLocalization) - Simple CSV localization system for Unreal Engine 4.
- [UE4GamepadUMG](https://github.com/EverNewJoy/UE4GamepadUMG) - Unreal Engine 4 gamepad plugin so you can use a gamepad like a mouse in UMG.
- [UMG Outliner](https://github.com/ichenpipi/UMGOutliner) - Unreal Engine 5 (UE5) editor plugin for inspecting and debugging live UMG widgets in PIE: widget tree, viewport picking, live property editing, and Sequencer animation preview.
- [UnrealImGui](https://github.com/segross/UnrealImGui) - Unreal plug-in that integrates Dear ImGui framework into Unreal Engine 4.
- [ViewportManager](https://github.com/jackcayc924/ViewportManager) - A C++ based plugin for Unreal Engine that allows for multiple customizable viewports.
- [VRUMGPlugin](https://github.com/mitchemmc/VRUMGPlugin) - A compatability layer between UE4 UMG and VR.

### Utilities

- [AsyncLoadingScreen](https://github.com/truong-bui/AsyncLoadingScreen) - Async Loading Screen is a free and open-source plugin for Unreal Engine. Async Loading Screen allows you to easily configure a Loading Screen System in the project settings, and automatically add a Loading Screen whenever you open a new level, without Level Streaming.
- [EnhancedCodeFlow](https://github.com/zompi2/UE4EnhancedCodeFlow) - Drastically improves the quality of life during the implementation of game flow in C++.
- [global-event-system-ue4](https://github.com/getnamo/GlobalEventSystem-Unreal) - A loosely coupled internal global event system (GES) plugin for the Unreal Engine. Aims to solve cross-map and cross-blueprint communication for reliable and inferable event flow.
- [Pool Manager](https://github.com/JanSeliv/PoolManager) - A plugin that helps reuse objects, improving game performance by maintaining a pool of objects for reuse instead of creating and destroying them each time.
- [RemCommon](https://github.com/RemRemRemRe/RemCommon) - Common utilities for gameplay in Unreal Engine.
- [RemRanges](https://github.com/RemRemRemRe/RemRanges) - Combination of IGRanges and ranges-v3 for Unreal.
- [StevesUEHelpers](https://github.com/sinbad/StevesUEHelpers) - A plugin adding a bunch of common helper functionality that I use in my UE projects.
- [SuperluminalPlugin](https://github.com/kitelightning/SuperluminalPlugin) - UE4 Plugin for Superluminal Profiler.
- [UE-EasyJWT](https://github.com/sha3sha3/UE-EasyJWT) - JWT wrapper (Engine Sub-system) for Unreal Engine.
- [Unreal Essential Suite](https://github.com/1SHAMAY1/Unreal-Essential-Suite) - Collection of 8 standalone, MIT-licensed UE 5.8+ C++ plugins covering locomotion, camera, interaction, inventory, quests, UI, asset validation, and Blueprint inspection (124/124 passing headless tests).
- [UnrealFastNoise](https://github.com/midgen/UnrealFastNoise) - Modular, Blueprint-friendly noise generation for UE4.
- [UnrealFastNoise2](https://github.com/DoubleDeez/UnrealFastNoise2) - A plugin that wraps [FastNoise2](https://GitHub.com/Auburn/FastNoise2), allowing you to use the FastNoise2 library in blueprints.
- [VictoryPlugin](https://github.com/EverNewJoy/VictoryPlugin) - Rama's Victory BP Plugin.
- [ZipUtility Plugin](https://github.com/getnamo/ZipUtility-Unreal) - Event driven 7zip utility plugin for Unreal Engine 4.

### World & Environment

- [cashgenUE](https://github.com/midgen/cashgenUE) - Runtime Procedural Terrain Generator for Unreal Engine.
- [Cesium for Unreal](https://github.com/CesiumGS/cesium-unreal) - Bringing the 3D geospatial ecosystem to Unreal Engine.
- [DungeonGenerator](https://github.com/orfeasel/DungeonGenerator) - An Unreal Engine 4 Dungeon Generator.
- [Greebler](https://github.com/alexismorin/Greebler) - UE4 and Unity plugin to automatically add rubble in the nooks and crannies of your scene.
- [HoudiniEngineForUnreal](https://github.com/sideeffects/HoudiniEngineForUnreal) - Houdini Engine for Unreal Engine is a plug-in that allows integration of Houdini technology into Unreal.
- [ProceduralDungeon](https://github.com/BenPyton/ProceduralDungeon) - This is an Unreal Engine 4/5 plugin to generate procedural dungeon.
- [StreetMap](https://github.com/MikeFricker/StreetMap) - Import OpenStreetMap data into Unreal Engine 4.
- [UnrealSandboxTerrain](https://github.com/bw2012/UnrealSandboxTerrain) - Smooth voxel terrain plugin.
- [VoxelPlugin](https://github.com/VoxelPlugin/VoxelPluginFreeLegacy) - Voxel plugin for Unreal Engine.

## Tools & Integrations

### Build, CI & Containers

- [game-ci](https://github.com/game-ci) - Open-source CI/CD tooling covering Unreal Engine (via RunUAT/BuildCookRun against your own licensed image), Unity, and Godot: GitHub Actions, a multi-provider build orchestrator (self-hosted, AWS, Kubernetes, and more), and a CLI.
- [Nuke.Unreal](https://github.com/microdee/Nuke.Unreal) - C# scriptable workflow for automating Unreal Engine project tasks embracing the [Nuke](https://nuke.build) target graph and fluent API tool bindings.
- [UE_QuickLaunch](https://github.com/ScottKirvan/UE_QuickLaunch) - A right-click UE project creator/launcher for Windows File Explorer.
- [UE4-Binary-Builder](https://github.com/ryanjon2040/Unreal-Binary-Builder) - An application designed to create installed Unreal Engine builds (aka Rocket builds) from Unreal Engine GitHub source.
- [ue4-docker](https://github.com/adamrehn/ue4-docker) - Windows and Linux containers for Unreal Engine 4.
- [UnrealVersionChanger](https://github.com/Gradess2019/UnrealVersionChanger) - Simple tool for faking UE version for Epic Games Store so we can install outdated / non-upgraded plugins to newer UE version without installing old UE.

### IDE & DCC Extensions

- [dcc-mcp-unreal](https://github.com/dcc-mcp/dcc-mcp-unreal) - MIT-licensed Unreal Engine MCP adapter built on dcc-mcp-core (embedded Python or standalone sidecar); requires a running Unreal Editor and Python >=3.9. Pre-Alpha (0.3.20) with capability-gated UE 4.18-5.9 detection and adaptation.
- [Mr-Mannequins-Tools](https://github.com/Jim-Kroovy/mr_mannequins_tools) - An add-on for Blender 2.8+ that enables export and import of animations and character meshes to and from UE4 without the need for re-targeting within Unreal Engine.
- [Retargeting Mixamo Animation Tool](https://terribilisstudio.fr/?section=MC) - Local Windows tool for converting Mixamo FBX rigs and animations for Unreal Engine, MetaHumans, and custom skeletons.
- [sublime-unreal-snippets](https://github.com/awforsythe/sublime-unreal-snippets) - A collection of Sublime Text 3 snippets for writing Unreal Engine 4 game code.
- [unreal-engine-skills](https://github.com/multipliedtwice/unreal-engine-skills) - Open-source agent skills (Claude Code, Codex, Gemini CLI) correcting common AI coding mistakes for Unreal Engine 5.9.
- [vscode-unreal-snippets](https://github.com/pseuplex/vscode-unreal-snippets) - Unreal Engine snippets based on https://GitHub.com/awforsythe/sublime-unreal-snippets.

### Diagnostics, Modding & Web Tools

- [Almighty](https://almighty.you/guides/import-glb-fbx-unreal-engine) - In-browser AI text-to-3D and image-to-3D generator exporting GLB/FBX/OBJ/STL with a UE5 import guide and free local GLB-to-FBX converter.
- [LocalizationUE4](https://github.com/rionix/LocalizationUE4) - Translation Editor for Unreal Engine 4.
- [micromegas](https://github.com/madesroches/micromegas) - Complete observability stack for UE5: instrumentation plugin, ingestion, SQL analytics and Grafana/notebook dashboards for logs, metrics and traces.
- [Mint Polycount Checker](https://mint.gg/polycount-checker) - Free in-browser GLB/glTF triangle, vertex, draw-call, texture-memory and file-size counter with per-platform budget verdicts, useful before importing assets into Unreal Engine.
- [optick](https://github.com/bombomby/optick) - C++ Profiler For Games.
- [PhysMat PBR Energy Calibrator](https://physmatlab.com/calibrator.html) - Free zero-upload browser-local IEC 61966-2-1 sRGB-to-Linear PBR albedo & metallic leak calibrator for UE5 Lumen and 0 KB LUT 4D Analytic SSS workflows ([benchmarks](https://github.com/physmat-lab/PhysMat-SSS)).
- [PortXR](https://github.com/EncidXVII/PortXR) - Open-source VR mod for existing Unreal Engine 4.22 to 5.6, Unity and Godot games: stereo rendering and motion controls through OpenXR, added and removed per game from a desktop app. Early access; Unreal Engine support is experimental.
- [UAssetAPI](https://github.com/atenfyr/UAssetAPI) - A low-level .NET library for reading and writing Unreal Engine 4 game assets.
- [ue-remote-exec](https://github.com/rfioly/ue-remote-exec) - Dependency-free Python client for the editor's built-in Python Remote Execution channel, plus a diagnostic that bisects discovery failures and a write-up of five undocumented traps in the protocol.
- [ue5-doctor](https://veristrux.com/ue5-doctor-demo.html) - Free zero-signup browser analyzer (and commercial CLI) for Unreal Engine 5.4-5.9 UBT, UAT, and Cook logs; maps `LNK2019`/`LNK2001` errors to missing `Build.cs` modules, flags memory-heavy `DefaultEngine.ini` settings, and checks `.uproject` plugin bloat.
- [UE5 Skeleton Checker](https://cosindra.ai/tools/ue5-skeleton-checker) - Free in-browser check of an FBX, GLB or glTF character against the UE5 Manny skeleton: missing bones, Mixamo names, fingers, extra bones and the root. No account, the file is not uploaded.
- [Unreal-Library](https://github.com/EliotVU/Unreal-Library) - UE Explorer's library for parsing data from games built with the Unreal Engine.

## Engine Forks

### Engine Builds & Language Integrations

- [UnrealEngine-Angelscript](https://github.com/Hazelight/UnrealEngine-Angelscript) - Angelscript Integration for Unreal Engine (__Note:__ Private repository, due to being a direct fork of the Unreal Engine source code. In order to view the repository, you must join the Epic Games organization. Learn how to do so [here](https://www.unrealengine.com/en-US/ue4-on-GitHub)).

## Assets & Media

### Terrain, 3D & Materials

- [TerraKit](https://github.com/khanglvm/terrakit) - Open-source (MIT) 16-bit hydraulically eroded UE5 Landscape heightmaps (.r16 + PNG-16), aligned RGBA splatmaps, normals, and WebGL2 3D viewer.

## Templates & Sample Projects

### Project & Plugin Templates

- [Nano](https://github.com/pfist/Nano) - A tiny template for tiny Unreal games.
- [PluginTemplate](https://github.com/shaderwitch/PluginTemplate) - A basic Unreal Template with Editor and Runtime Module.
- [RemMyBlank](https://github.com/RemRemRemRe/RemMyBlank) - Blank Unreal Engine plugin template.
- [TP_2DSideScrollerBP](https://github.com/CobraCodeDev/TP_2DSideScrollerBP) - Basic 2D side scroller Blueprint template for Unreal Engine 5.

### Sample Games & Systems

- [ALIS](https://github.com/fallintodusk/alis) - Open-source UE5 survival game with modular C++ gameplay and editor plugins, data-driven JSON definitions, AI-agent-friendly flows.
- [AnimatedCrosshairsUE4](https://github.com/BitReign/AnimatedCrosshairsUE4) - Animated Crosshairs for Unreal Engine 4 provides 17 ready to use animated UMG widgets including demo scene to test their combination.
- [ArthursAudioBPs](https://github.com/ArthurBarthur/ArthursAudioBPs) - UE4 project with various examples of audio-related stuff like visualizers, generators etc.
- [Bomber](https://github.com/JanSeliv/Bomber) - This project could be useful for learners, demonstrating a clean code base, the newest UE5 features, and multiplayer functionalities.
- [CelShader](https://github.com/antidamage/CelShader) - Advanced CelShader project for Unreal Engine 4.
- [CensoredUE4](https://github.com/BitReign/CensoredUE4) - World space area censoring solution for Unreal Engine 4. It is using blueprint actor for censoring and can be attached to any other blueprint actor like characters.
- [GASShooter](https://github.com/tranek/GASShooter) - Advanced FPS/TPS Sample Project for Unreal Engine 4's GameplayAbilitySystem plugin.
- [Horizontal 360 Radar](https://github.com/angelhodar/OpenRPG_RadarSystem) - Horizontal 360º rich featured radar system, typically seen in games like Skyrim, for Unreal Engine 4.
- [Inventory + Equipment System](https://github.com/angelhodar/OpenRPG_Inventory) - Generic and fully featured multipurpose inventory container and equipment system for Unreal Engine 4.
- [MassSample](https://github.com/Megafunk/MassSample) - Community Mass Sample.
- [Narxim-GAS-Example](https://github.com/Narxim/Narxim-GAS-Example) - A basic setup for using Epic's Gameplay Ability System.
- [OceanProject](https://github.com/UE4-OceanProject/OceanProject) - An Ocean Simulation project for Unreal Engine 4.
- [OpenLand](https://github.com/GDi4K/unreal-openland) - An OpenSource Landscape Auto Material.
- [ParagonUIPrototyping](https://github.com/roman-dzieciol/ParagonUIPrototyping) - Paragon UI Prototyping using UE4.11 UMG.
- [Quests](https://github.com/angelhodar/OpenRPG_Quest) - Efficient and rich featured quests system for Unreal Engine 4.
- [Stats + Attributes](https://github.com/angelhodar/OpenRPG_Stats) - A powerful stats, attributes, leveling system and much more for Unreal Engine 4!
- [UE4-AuroraEffect](https://github.com/Andicraft/UE4-AuroraEffect) - A raymarched aurora borealis effect for Unreal 4.
- [ue4-canvas-gui](https://github.com/MaddyOff/ue4-canvas-gui) - It's a simple Canvas GUI for Unreal Engine 4 with mouse operation.
- [Ue4MarchingCubes](https://github.com/mishanyaqq/Ue4MarchingCubes) - 3D Perlin Noise using Marching cubes algorithm for Unreal Engine 4.
- [UE5-StylizedPostProcess](https://github.com/ymt3d/UE5-StylizedPostProcess) - Stylized Post Process for Unreal Engine 5.
- [UMG-MoveableWindow](https://github.com/insthync/UMG-MoveableWindow) - Draggable UMG window widget example for Unreal Engine.
- [UMG-ResizableWidget](https://github.com/MWadstein/UMG-ResizableWidget) - Resizable Widget for UMG for Unreal Engine 4.
- [Unreal-UMG-3DObjectInWidget](https://github.com/Tolc/Unreal-UMG-3DObjectInWidget) - A simple Unreal Engine 4 project (precisely 4.7.4) showing how to render a 3D object/mesh in a UMG widget.

## Documentation & Learning

### Guides, Cheat Sheets & Reference

- [awesome-unreal](https://github.com/insthync/awesome-unreal) - Categorized collection of open-source Unreal Engine 4 and 5 repositories.
- [Game Development & Unreal Engine Programming Guide](https://github.com/ikrima/gamedevguide) - Comprehensive Unreal Engine and game development programming guide (ikrima.dev).
- [GASDocumentation](https://github.com/tranek/GASDocumentation) - My understanding of Unreal Engine 4's GameplayAbilitySystem plugin with a simple multiplayer sample project.
- [Guide-UnrealEngine](https://github.com/MrRobinOfficial/Guide-UnrealEngine) - This repository is designed to help developers learn how to get started with Unreal Engine. This project includes tutorials and examples for using these tools with the Unreal Engine and C++.
- [How to use Claude Code with Unreal Engine](https://starterloot.com/guides/how-to-use-claude-code-with-unreal-engine/) - Beginner setup guide for connecting Claude Code to Unreal Editor with Epic's Unreal MCP plugin.
- [RespawnStack](https://respawnstack.com/) - Curated directory of AI tools for game development (art, audio, code, production).
- [UE4-CheatSheet](https://github.com/jbtronics/UE4-CheatSheet) - An Cheat Sheet for Unreal Engine 4 C++ programming, licensed under CC BY-NC-SA 4.0.
- [UE4-Plugin-Resources](https://github.com/shaderwitch/UE4-Plugin-Resources) - A list of community resources for Slate, Graphs, and UE4 Plugin Development.
- [unrealcpp](https://github.com/Harrison1/unrealcpp) - Unreal Engine 4 C++ examples.

## Footnotes

See [Archived Resources](archived.md) for repositories that have been archived on GitHub.