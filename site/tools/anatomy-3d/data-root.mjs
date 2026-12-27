/* Where the heavy 3D anatomy data (models, meshes, textures) is read from.
   In source and in the checks the files sit next to the pages. In the published site the
   anatomy repository (diasostiki-spoudi-anatomia) serves them: the main site's build
   (tools/ci/pages-artifact.py) rewrites the line below. The exploded page keeps its own copy of the
   rule (ui-tools/anatomy-3d/exploded/index.html), so that it stays one file that opens offline. */
export const DATA_ROOT=new URL('../../',import.meta.url).href;
